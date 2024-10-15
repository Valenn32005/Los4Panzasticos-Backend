from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from getpokemons import obtener_pokemons
from get_moves_id import obtener_movimiento, obtener_movimientos
from Endpoint_get_moves_id_po import obtener_nombres_por_movimiento
from get_teams import obtener_equipos
from ENDPOINT_GET_NATURE import obtener_nature
from get_pokemon_id import obtener_pokemon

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

class pokemon_equipo(BaseModel):
    id_pokemon_equipo: int
    id_pokemon_base: int
    id_habilidad: int
    EV: dict['str', 'int']
    naturaleza: int

class equipo(BaseModel):
    id_equipo: int
    nombre: str
    generacion: int
    pokemones: list[int] | list[str]

class info_pokemon(BaseModel):
    id: int
    nombre: str
    altura: int
    peso: int
    clase: list[str]
    habilidades: list[str]    
    egg_group: list[str]
    estadisticas:list[int]
    imagen: str
    debilidades: list[str]
    movimientos_lvlup: list[str] | None = None
    movimientos_huevo: list[str] | None = None
    movimientos_maquina: list[str] | None = None 
    
app_pokemon = FastAPI()

lista_pokemons= obtener_pokemons('/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv','/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_types.csv','/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv')

lista_equipos: list[equipo] = []

#ENDPOINTS POKEMONS
@app_pokemon.get("/")
def root():
    return {"Bienvenido a mi pagina!"}

@app_pokemon.get("/pokemons/")
def list():
    return lista_pokemons

@app_pokemon.get("/pokemons/{pokemon_id}")
def show(pokemon_id: int):
    pokemon_a_mostrar=obtener_pokemon(pokemon_id)
    if pokemon_a_mostrar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Id ingresada no valida.')
    return pokemon_a_mostrar.dict(exclude={"movimientos_lvlup","movimientos_huevo","movimientos_maquina"})

@app_pokemon.get("/pokemons/moves/{id_move}")
def obtener_pokemons_por_movimiento(id_move:int):
    nombres_por_move = obtener_nombres_por_movimiento(id_move)
    if nombres_por_move is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID de movimiento no valida")
    return nombres_por_move

@app_pokemon.get("/pokemons/{id_pokemon}/moves")
def mostrar_movimientos(id_pokemon: int):
    moves_por_pokemon=obtener_pokemon(id_pokemon)
    if moves_por_pokemon is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Id ingresada no valida.')
    info_moves= {"movimientos_lvlup":moves_por_pokemon.movimientos_lvlup,
                 "movimientos_egg":moves_por_pokemon.movimientos_huevo,
                 "movimientos_maquina": moves_por_pokemon.movimientos_maquina
                }
    return info_moves

@app_pokemon.delete("/pokemons/{pokemon_id}")
def eliminar_pokemon_por_id(pokemon_id: int):
    global lista_pokemons
    for pokemon in lista_pokemons:
        if pokemon.id==pokemon_id:
            lista_pokemons.remove(pokemon)
            return{"mensaje":f"Pokemon de ID {pokemon_id} eliminado"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Pokemon de ID {pokemon_id} no existente")

#ENDPOINTS MOVES
@app_pokemon.get("/moves")
def mostrar_movimientos():
    return obtener_movimientos('/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv')

@app_pokemon.get("/moves/{id_movimiento}")
def mostrar_movimiento(id_movimiento:int):
    movimiento = obtener_movimiento(id_movimiento, '/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv')
    if movimiento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No existe el movimiento')
    return movimiento

#ENDPOINTS TEAMS
@app_pokemon.get("/teams")
def mostrar_equipos():
    return obtener_equipos('/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv')

@app_pokemon.delete("/teams/{equipo_id}")
def eliminar_equipos_por_id(equipo_id: int):
    global lista_equipos
    for equipo.id_equipo in lista_equipos:
        if equipo.id_equipo == equipo_id:
            lista_equipos.remove(equipo)
            return f"Equipo con ID: {equipo.id_equipo} eliminado"
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Equipo de ID {equipo.id_equipo} no existente")

@app_pokemon.get("/natures")
def obtener_naturalezas():
    return obtener_nature()
