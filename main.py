from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from endpoints.ep_pokemons.getpokemons import obtener_pokemons
from endpoints.ep_pokemons.ENDPOINT_GET_NATURE import obtener_nature
from endpoints.ep_pokemons.get_pokemon_id import obtener_pokemon
from endpoints.ep_moves.get_moves_id import obtener_movimiento, obtener_movimientos
from endpoints.ep_moves.Endpoint_get_moves_id_po import obtener_nombres_por_movimiento
from endpoints.ep_teams.get_teams import obtener_equipos
from endpoints.ep_teams.get_teams_id import obtener_equipo
from endpoints.ep_teams.post_update_teams import validar_equipo,finalizar_creacion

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
    ids_movimientos: list[int]
    ids_habilidades: list[int] | None
    EV: dict['str', 'int']
    estadisticas : list[str] | None = None
    naturaleza: int


class equipo(BaseModel):
    id_equipo: int
    nombre: str
    generacion: int
    pokemones: list[pokemon_equipo]

class pokemon_equipo_create(BaseModel):
    id_pokemon_base: int
    ids_movimientos: list[int]
    EV: dict['str', 'int']
    naturaleza: int

class equipocreate(BaseModel):
    nombre: str
    generacion: int
    pokemones:list[pokemon_equipo_create] 

class info_pokemon(BaseModel):
    id: int
    nombre: str
    altura: float
    peso: float
    clase: list[str]
    habilidades: list[str]    
    egg_group: list[str]
    estadisticas:list[int]
    imagen: str
    debilidades: list[int]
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
    return pokemon_a_mostrar.model_dump(exclude={"movimientos_lvlup","movimientos_huevo","movimientos_maquina"})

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
@app_pokemon.get("/moves/")
def mostrar_movimientos():
    return obtener_movimientos('/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv')

@app_pokemon.get("/moves/{id_movimiento}")
def mostrar_movimiento(id_movimiento:int):
    movimiento = obtener_movimiento(id_movimiento, '/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv')
    if movimiento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No existe el movimiento')
    return movimiento

#ENDPOINTS TEAMS
@app_pokemon.get("/teams/")
def mostrar_equipos():
    global lista_equipos
    return obtener_equipos(lista_equipos)

@app_pokemon.get("/teams/{equipo_id}")
def mostrar_equipo(equipo_id: int):
    equipo = obtener_equipo(equipo_id, '/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_stats.csv', '/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_abilities.csv')
    if equipo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No existe el equipo')
    return equipo

@app_pokemon.post("/teams/",status_code=status.HTTP_201_CREATED)
def create_team(equipo_a_crear: equipocreate) -> equipo:
    if validar_equipo(equipo_a_crear) is False:
        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Equipo a crear no valido, posible fallo en EVs o lógica que no se alinea con lo ingresado en la generación.")
    equipo_finalizado=finalizar_creacion(equipo_a_crear)
    lista_equipos.append(equipo_finalizado)
    return equipo_finalizado

@app_pokemon.put("/teams/{id_equipo}")
def actualizar_equipo(id_equipo: int, equipo_a_actualizar:equipocreate):
    for i,a in enumerate(lista_equipos):
        if a.id_equipo== id_equipo and validar_equipo(equipo_a_actualizar):
            equipo_finalizado=finalizar_creacion(equipo_a_actualizar)
            lista_equipos[i] = equipo_finalizado
            return equipo_a_actualizar
        else:
            raise HTTPException(
                status_code=status.HTTP_406_NOT_ACCEPTABLE, detail='Actualizaciones no validas, posible fallo en EVs o logica que no se alinea a lo ingresado en la generacion'
            )
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail='Equipo no encontrado'
    )

@app_pokemon.delete("/teams/{equipo_id}")
def eliminar_equipos_por_id(equipo_id: int):
    global lista_equipos
    for equipo in lista_equipos:
        if equipo.id_equipo == equipo_id:
            lista_equipos.remove(equipo)
            return f"Equipo con ID: {equipo.id_equipo} eliminado"
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Equipo de ID {equipo_id} no existente")

@app_pokemon.get("/natures/")
def obtener_naturalezas():
    return obtener_nature()
