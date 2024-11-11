import sys
sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from functions import obtener_lineas
from models.clase import clases
from models.egg_group import egg_group
from models.relacion_tipo import relacion_tipo
from models.estadisticas import estadisticas

lineas_clases_csv= obtener_lineas('/home/usuario/tp2/tp2_parte1/archivos_csv/types.csv')
lineas_nombres_clases_csv=  obtener_lineas('/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv')

lista_huevos_csv= obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_egg_groups.csv")
lista_huevo_nombre_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/egg_group_prose.csv")

lineas_type_efficacy_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/type_efficacy.csv")

lineas_stats_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_stats.csv")

def obtener_nombre_clase(id_clase):
    nombre_clase= None
    for nombre in lineas_nombres_clases_csv:
        if (int(nombre[0]) == id_clase and int(nombre[1]) == 7):
            nombre_clase=nombre[2]
    return (nombre_clase)

def obtener_clases():
    lista_clases=[]
    for linea in lineas_clases_csv:
        if (int(linea[0]) != 10002):
            clase_aniadir = clases(id_clase= linea[0], nombre=obtener_nombre_clase(int(linea[0])))
        else:
            clase_aniadir = clases(id_clase= linea[0], nombre="Sombra")
        lista_clases.append(clase_aniadir)
    return lista_clases

def obtener_nombre_huevo (id_huevo):
    nombre_huevo = None
    for nombre in lista_huevo_nombre_csv:
        if (int(nombre[0]) == id_huevo and int(nombre[1]) == 7):
            nombre_huevo = nombre[2]
    return (nombre_huevo)


def obtener_egg_group():
    lista_IDS_huevos = []
    lista_eggs=[]
    for linea in lista_huevos_csv:
        if not (int(linea[1]) in lista_IDS_huevos):
            lista_IDS_huevos.append(int(linea[1]))
    for id in lista_IDS_huevos:
        huevo_aniadir = egg_group(id_egg = id, nombre=obtener_nombre_huevo(id))
        lista_eggs.append(huevo_aniadir)
    return lista_eggs


def obtener_relaciones_clases():
    lista_relaciones=[]
    for linea in lineas_type_efficacy_csv:
        relacion_aniadir = relacion_tipo (id_relacion = int(linea[0]), id_clase_a_comparar = int(linea[1]), damage_factor = int(linea[2]))
        lista_relaciones.append(relacion_aniadir)
    return lista_relaciones

def obtener_ids_pokemon_stats ():
    lista_ids = []
    for linea in lineas_stats_csv:
        if not (int(linea[0]) in lista_ids):
            lista_ids.append(int(linea[0]))
    return lista_ids

def stat_individual(id_pokemon):
    estadistica_individual = estadisticas(id_stats = id_pokemon)
    for linea in lineas_stats_csv:
        contador = 0
        while (int(linea[0]) == id_pokemon and contador < 6):
            if (int(linea[1]) == 1):
                estadistica_individual.hp = int(linea[2])
            if (int(linea[1]) == 2):
                estadistica_individual.attack = int(linea[2])
            if (int(linea[1]) == 3):
                estadistica_individual.defense = int(linea[2])
            if (int(linea[1]) == 4):
                estadistica_individual.special_attack = int(linea[2])
            if (int(linea[1]) == 5):
                estadistica_individual.special_defense = int(linea[2])
            if (int(linea[1]) == 6):
                estadistica_individual.speed = int(linea[2])
            contador+=1
    return estadistica_individual

def obtener_stats():
    lista_stats = []
    lista_ids = obtener_ids_pokemon_stats()
    for id in lista_ids:
        lista_stats.append(stat_individual(id))
    return lista_stats
