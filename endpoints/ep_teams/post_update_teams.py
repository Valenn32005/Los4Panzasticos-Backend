from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel 
  
lista_stats_posibles = ["hp","attack","defense","special-attack","special-defense","speed"]

class pokemon_equipo(BaseModel):
    id_pokemon_equipo: int | None = None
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
    if generacion > 9 or generacion < 1:
        return False
    return True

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

def validar_suma_evs(equipo):
    for pokemon in equipo.pokemones:
        suma_evs = sum(pokemon.EV.values())
    if suma_evs > 510:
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

def validar_equipo(equipo: equipocreate):
    from functions import obtener_lineas
    pokemon_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv")
    moves_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv")
    generacion_valida = obtener_pokemons_generacion(equipo.generacion,pokemon_csv)
    
    if not validar_generacion(equipo.generacion):
        return False
    
    if not validar_evs_pokemones(equipo):
        return False
    
    if validar_moves(equipo,moves_csv) and validar_cant_pokemones(equipo) and validar_suma_evs(equipo) and validar_generacion_pokemones(generacion_valida,equipo):
        return True
    return False

def validar_y_corregir_evs(equipo):
    for pokemon in equipo.pokemones:
        # Agregar las claves faltantes con valor 0
        for stat in lista_stats_posibles:
            if stat not in pokemon.EV:
                pokemon.EV[stat] = 0
    return equipo

def finalizar_creacion(equipo_a_crear):
    from main import lista_equipos
    pokemones_a_crear = []
    for pokemon in equipo_a_crear.pokemones:
        pokemon = pokemon.model_dump()
        pokemon["ids_habilidades"] = None
        pokemones_a_crear.append(pokemon)
    pokemones_aptos = [pokemon_equipo(**pokemon) for pokemon in pokemones_a_crear]
    Equipo = equipo(
        id_equipo=len(lista_equipos),
        nombre=equipo_a_crear.nombre,
        generacion=equipo_a_crear.generacion,
        pokemones=pokemones_aptos
    )

    equipo_finalizado=validar_y_corregir_evs(Equipo)
    contador_id_equipo=0
    for pokemon in equipo_finalizado.pokemones:
        pokemon.id_pokemon_equipo = contador_id_equipo
        contador_id_equipo +=1
    return equipo_finalizado
