import csv
from pydantic import BaseModel
from getpokemons import obtener_lineas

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

def obtener_nombres_pokemones (lista_ids, pokemon_csv):
    nombres_pokemones = []
    lineas_pokemones = obtener_lineas(pokemon_csv)
    for linea in lineas_pokemones:
        for pokemon in lista_pokemones_equipo:
            for id in lista_ids:
                if (pokemon.id_pokemon_equipo == id):
                    if (pokemon.id_pokemon_equipo == int(linea[0])):
                        nombres_pokemones.append(linea[1])
    return (nombres_pokemones)

def obtener_equipos (pokemon_csv):
    info_equipos : list[equipo] = []
    for linea in lista_equipos:
        var_equipo = equipo(id_equipo = int(linea.id_equipo), nombre = linea.nombre, generacion = linea.generacion, pokemones = obtener_nombres_pokemones(linea.pokemones, pokemon_csv))
        info_equipos.append(var_equipo)
    return info_equipos
