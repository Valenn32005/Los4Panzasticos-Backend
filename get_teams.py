import csv
from pydantic import BaseModel
from getpokemons import obtener_lineas


class pokemon_equipo(BaseModel):
    id_pokemon_equipo: int
    id_pokemon_base: int
    ids_movimientos: list[int]
    EV: dict['str', 'int']
    estadisticas : list[str] | None = None
    naturaleza: int

class equipo(BaseModel):
    id_equipo: int
    nombre: str
    generacion: int
    pokemones: list[pokemon_equipo] | list[int]


lista_pokemones_equipo: list[pokemon_equipo] = [
    pokemon_equipo(id_pokemon_equipo = 1, id_pokemon_base = 25, ids_movimientos = [23,64], EV = {"hp": 100,
    "attack": 120,
    "defense": 80,
    "special-attack": 60,
    "special_defense": 50,
    "speed": 40,
    "accuracy": 30,
    "evasion": 30}, estadisticas = None, naturaleza = 2),

    pokemon_equipo(id_pokemon_equipo = 2, id_pokemon_base = 1, ids_movimientos = [43], EV = {"hp": 90,
    "attack": 110,
    "defense": 70,
    "special-attack": 85,
    "special_defense": 40,
    "speed": 60,
    "accuracy": 30,
    "evasion": 25}, estadisticas = None, naturaleza = 3),

    pokemon_equipo(id_pokemon_equipo = 3, id_pokemon_base = 10, ids_movimientos = [23, 1, 2], EV = {"hp": 130,
    "attack": 100,
    "defense": 90,
    "special-attack": 50,
    "special_defense": 40,
    "speed": 60,
    "accuracy": 25,
    "evasion": 15}, estadisticas = None, naturaleza = 5)
]


lista_equipos: list[equipo] = [
    equipo(id_equipo=1, nombre='equipo 1', generacion = 1, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[1], lista_pokemones_equipo[2]]),
    equipo(id_equipo=2, nombre='equipo 2', generacion = 2, pokemones = [lista_pokemones_equipo[2]]),
    equipo(id_equipo=3, nombre='equipo 3', generacion = 3, pokemones = [lista_pokemones_equipo[1]]),
    equipo(id_equipo=4, nombre='equipo 4', generacion = 4, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[2]]),
]

def obtener_ids_pokemones (lista_pok_equipo):
    ids_pokemones = []
    for pokemon_equipo in lista_pok_equipo:
        ids_pokemones.append(pokemon_equipo.id_pokemon_base)
    return (ids_pokemones)

def obtener_equipos (lista_equipos):
    info_equipos : list[equipo] = []
    for linea in lista_equipos:
        var_equipo = equipo(id_equipo = int(linea.id_equipo), nombre = linea.nombre, generacion = linea.generacion, pokemones = obtener_ids_pokemones(linea.pokemones))
        info_equipos.append(var_equipo)
    return info_equipos
