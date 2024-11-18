from sqlmodel import select
import sys
sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from functions import obtener_lineas
from database import SessionDep
from models.pokemons import pokemones
from models.equipo import equipocreate
from models.pokemones_mov_huevo import pokemones_mov_huevo
from models.pokemones_mov_lvlup import pokemones_mov_lvlup
from models.pokemones_mov_maquina import pokemones_mov_maquina

lista_moves=obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv")
    
def obtener_pokemons_generacion(id_gen, pokemon_csv):
    lineas_pokemon_csv=obtener_lineas(pokemon_csv)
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
    
    for linea in lineas_pokemon_csv:
        pokemon_id = int(linea[0])
        if pokemon_id <= limites_generacion[id_gen]:
            pokemons_generacion.append(pokemon_id)
    
    return pokemons_generacion

def validar_generacion(equipo_a_crear: equipocreate):
    pokemon_csv="/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv"
    lista_generaciones=obtener_pokemons_generacion(equipo_a_crear.generacion,pokemon_csv)
    if equipo_a_crear.generacion > 9 or equipo_a_crear.generacion < 1:
        return False
    for i in range(len(equipo_a_crear.pokemones_a_crear)):
        if equipo_a_crear.pokemones_a_crear[i].id_pokemon_base not in lista_generaciones:
            return False
    return True

def validar_pokemons(equipo_a_crear: equipocreate,session: SessionDep):
    for pokemon in equipo_a_crear.pokemones_a_crear:
        existe_pokemon = session.exec(select(pokemones).where(pokemones.id_pokemon==pokemon.id_pokemon_base)).first()
        if not existe_pokemon:
            return False
        return True

def validar_suma_evs(equipo: equipocreate) -> bool:
    for pokemon in equipo.pokemones_a_crear:
        suma_evs = sum(
            getattr(pokemon.evs, stat) for stat in ['hp', 'attack', 'defense', 'special_attack', 'special_defense', 'speed']
        )
        if suma_evs > 510:
            return False
    return True

def validar_cant_pokemones(equipo: equipocreate):
    if len(equipo.pokemones_a_crear) > 6:
            return False
    return True

def validar_movimientos(equipo: equipocreate,session: SessionDep) -> bool:
    for pokemon in equipo.pokemones_a_crear:
        movimientos = [
            pokemon.id_movimiento_1,
            pokemon.id_movimiento_2,
            pokemon.id_movimiento_3,
            pokemon.id_movimiento_4
        ]
        for movimiento in movimientos:
            if movimiento is None:
                continue
            existe_en_maquina = session.exec(select(pokemones_mov_maquina).where(pokemones_mov_maquina.id_pokemon == pokemon.id_pokemon_base,pokemones_mov_maquina.id_movimiento == movimiento)).first() is not None
            
            existe_en_lvlup = session.exec(select(pokemones_mov_lvlup).where(pokemones_mov_lvlup.id_pokemon == pokemon.id_pokemon_base,pokemones_mov_lvlup.id_movimiento == movimiento)).first() is not None
            
            existe_en_egg = session.exec(select(pokemones_mov_huevo).where(pokemones_mov_huevo.id_pokemon == pokemon.id_pokemon_base,pokemones_mov_huevo.id_movimiento == movimiento)).first() is not None
            
            if not (existe_en_maquina or existe_en_lvlup or existe_en_egg):
                return False
    return True

def validar_equipo(equipo: equipocreate):    
    if validar_cant_pokemones(equipo) and validar_suma_evs(equipo):
        return True
    return False
