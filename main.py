from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from getpokemons import obtener_pokemons
from get_moves_id import obtener_movimiento, obtener_movimientos


class pokemons(BaseModel):
    id: int
    nombre: str
    imagen: str
    clase: list[str]

class movimientos(BaseModel):
    id: int
    nombre: str
    tipo: str
    potencia: int | None = None
    precision: int | None = None
    usos: int | None = None
    generacion: str
    categoria: str
    efecto: str

class equipos(BaseModel):
    id: int
    nombre: str
    pokemones: list[int] 

class info_pokemon(BaseModel):
    id: int
    imagen: str
    altura: int
    peso: int
    habilidades: list[str]
    movimientos_por_levelup : list[str]
    movimientos_por_evolucionar: list[str]
    movimientos_por_tm: list[str]
    movimientos_por_huevo: list[str]
    
app_pokemon = FastAPI()


lista_pokemons= obtener_pokemons('/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv','/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_types.csv','/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv')

@app_pokemon.get("/")
def root():
    return {"Bienvenido a mi pagina!"}

@app_pokemon.get("/pokemons/")
def list():
    return lista_pokemons


@app_pokemon.get("/moves")
def mostrar_movimientos():
    return obtener_movimientos('/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv')


@app_pokemon.get("/moves/{id_movimiento}")
def mostrar_movimiento(id_movimiento:int):
    movimiento = obtener_movimiento(id_movimiento, '/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv')
    if movimiento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No existe el movimiento')
    return movimiento

@app_pokemon.delete("/pokemon/{pokemon_id}",status_code=status.HTTP_204_NO_CONTENT)

def eliminar_pokemon_por_id(pokemon_id: int):
    global lista_pokemons
    pokemon_existente = next((pokemon for pokemon in lista_pokemons if pokemon.id == pokemon_id), None)
    if pokemon_existente is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pokémon no encontrado")

    lista_pokemons = [pokemon for pokemon in lista_pokemons if pokemon.id != pokemon_id]
    return {"message": f"Pokémon con ID {pokemon_id} eliminado."}
