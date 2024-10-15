from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel 
  
lista_stats_posibles = ["hp","attack","defense","special-attack","special-defense","speed","accuracy","evasion"]

class pokemon_equipo(BaseModel):
    id_pokemon_equipo: int | None = None
    id_pokemon_base: int
    ids_movimientos: list[int]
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

app_pokemon = FastAPI()
    
def obtener_pokemons_generacion(id_gen, pokemon_csv):
    limites_generacion = {
        1: 151,
        2: 251,
        3: 386,
        4: 493,
        5: 649,
        6: 721,
        7: 809,
        8: 905,
        9: 1010
    }
    
    if id_gen not in limites_generacion:
        return []

    pokemons_generacion = []
    
    for linea in pokemon_csv:
        pokemon_id = int(linea[0])
        pokemon_nombre = int(linea[0])
        
        if pokemon_id <= limites_generacion[id_gen]:
            pokemons_generacion.append(pokemon_nombre)
    
    return pokemons_generacion

def validar_generacion(generacion):
    return generacion < 1 or generacion > 9

def validar_generacion_pokemones(lista_generaciones,equipo):
    for i in range(len(equipo.pokemones)):
        if equipo.pokemones[i].id_pokemon_base not in lista_generaciones:
            return False
    return True
def validar_evs_pokemones(equipo):
    for i in range(len(equipo.pokemones)):
        for clave in equipo.pokemones[i].EV.keys():
            if clave not in lista_stats_posibles:
                return False
    return True

def validar_cant_pokemones(equipo):
    if len(equipo.pokemones) > 6:
            return False
    return True

def validar_moves(equipo,lista_moves):
    for i in range(len(equipo.pokemones)):
        for movimiento in equipo.pokemones[i].ids_movimientos:
            existe_el_mov=False
            for linea in lista_moves:
                if int(linea[0]) == movimiento:
                    existe_el_mov=True
                    if int(linea[2]) > equipo.generacion:
                        return False
                    break
            if not existe_el_mov:
                return False
    return True

def validar_equipo(equipo):
    from functions import obtener_lineas
    pokemon_csv = obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/pokemon.csv")
    moves_csv = obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/moves.csv")
    generacion_valida = obtener_pokemons_generacion(equipo.generacion,pokemon_csv)
    if validar_generacion(equipo.generacion) and validar_generacion_pokemones(generacion_valida,equipo) and validar_evs_pokemones(equipo) and validar_cant_pokemones(equipo) and validar_moves(equipo,moves_csv):
        return True
    return False
