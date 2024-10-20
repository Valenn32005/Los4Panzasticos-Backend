import csv
from pydantic import BaseModel
from getpokemons import obtener_lineas
    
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
    pokemones: list[pokemon_equipo] | list[str]


lista_pokemones_equipo: list[pokemon_equipo] = [
    pokemon_equipo(id_pokemon_equipo = 1, id_pokemon_base = 25, ids_movimientos = [23,64], ids_habilidades = None, EV = {"hp": 100,
    "attack": 120,
    "defense": 80,
    "special-attack": 60,
    "special-defense": 50,
    "speed": 40}, estadisticas = None, naturaleza = 2),

    pokemon_equipo(id_pokemon_equipo = 2, id_pokemon_base = 1, ids_movimientos = [43], ids_habilidades = None, EV = {"hp": 90,
    "attack": 110,
    "defense": 70,
    "special-attack": 85,
    "special-defense": 40,
    "speed": 60}, estadisticas = None, naturaleza = 3),

    pokemon_equipo(id_pokemon_equipo = 3, id_pokemon_base = 10, ids_movimientos = [23, 1, 2], ids_habilidades = None, EV = {"hp": 130,
    "attack": 100,
    "defense": 90,
    "special-attack": 50,
    "special-defense": 40,
    "speed": 60}, estadisticas = None, naturaleza = 5)
]


lista_equipos: list[equipo] = [
    equipo(id_equipo=1, nombre='equipo 1', generacion = 1, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[1], lista_pokemones_equipo[2]]),
    equipo(id_equipo=2, nombre='equipo 2', generacion = 2, pokemones = [lista_pokemones_equipo[2]]),
    equipo(id_equipo=3, nombre='equipo 3', generacion = 3, pokemones = [lista_pokemones_equipo[1]]),
    equipo(id_equipo=4, nombre='equipo 4', generacion = 4, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[2]]),
]

def obtener_stats (id_base, pokemon_stats_csv):
    lista_stats : list[str] = []
    from get_pokemon_id import obtener_nombre_stats
    lista_stats_pokemon = obtener_lineas(pokemon_stats_csv)
    local_language_id = 7
    for stat in lista_stats_pokemon:
        if (int(stat[0]) == id_base):
            stat_id = int(stat[1])
            base_stat = int(stat[2])
            nombre_stat = obtener_nombre_stats(stat_id, local_language_id)
            if nombre_stat:
                lista_stats.append(f"{nombre_stat}: {base_stat}")
    return lista_stats

def obtener_ids_habilidad (id_base, abilities_csv):
    lista_ability_id: list[int] = []
    lista_habilidades = obtener_lineas(abilities_csv)
    for habilidad in lista_habilidades:
        if (int(habilidad[0]) == id_base):
            lista_ability_id.append(int(habilidad[1]))
    return lista_ability_id


def sumar_EVs(lista_stats, dict_EV):
    lista_stats_modificadas = []
    for stat in lista_stats:
        if ((stat.split())[0] == 'hp:'):
            stat_mod = int((stat.split())[1]) + dict_EV["hp"]
            lista_stats_modificadas.append("hp: "+ str(stat_mod))
        elif ((stat.split())[0] == 'attack:'):
            stat_mod = int((stat.split())[1]) + dict_EV["attack"]
            lista_stats_modificadas.append("attack: "+  str(stat_mod))
        elif ((stat.split())[0] == 'defense:'):
            stat_mod = int((stat.split())[1]) + dict_EV["defense"]
            lista_stats_modificadas.append("defense: "+  str(stat_mod))
        elif ((stat.split())[0] == 'special-attack:'):
            stat_mod = int((stat.split())[1]) + dict_EV["special-attack"]
            lista_stats_modificadas.append("special-attack: "+  str(stat_mod))
        elif ((stat.split())[0] == 'special-defense:'):
            stat_mod = int((stat.split())[1]) + dict_EV["special-defense"]
            lista_stats_modificadas.append("special-defense: "+  str(stat_mod))
        elif ((stat.split())[0] == 'speed:'):
            stat_mod = int((stat.split())[1]) + dict_EV["speed"]
            lista_stats_modificadas.append("speed: "+  str(stat_mod))
    return lista_stats_modificadas


def completar_pokemones(lista_pokemones_equipo, pokemon_stats_csv, abilities_csv):
    lista_pokemones: list[pokemon_equipo] = []
    for pokemon in lista_pokemones_equipo:
        pokemon.ids_habilidades = obtener_ids_habilidad(pokemon.id_pokemon_base, abilities_csv)
        pokemon.estadisticas = sumar_EVs(obtener_stats(pokemon.id_pokemon_base, pokemon_stats_csv), pokemon.EV)
        lista_pokemones.append(pokemon)
    return(lista_pokemones)


def obtener_equipo(id_equipo, pokemon_stats_csv, abilities_csv):
    from main import lista_equipos
    for linea in lista_equipos:
        if (linea.id_equipo == id_equipo):
            equipo_pedido = linea
            equipo_pedido.pokemones = completar_pokemones(linea.pokemones, pokemon_stats_csv, abilities_csv)
            return equipo_pedido
    return None

