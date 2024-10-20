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

lista_equipos: list[equipo] = []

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
