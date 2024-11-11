import sys
sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from functions import obtener_lineas
from models.clase import clases, relacion_tipo
from models.egg_group import egg_group
from models.estadisticas import estadisticas
from models.pokemons import pokemones
from models.habilidades import habilidades
from models.naturalezas import naturalezas
from models.movimientos import movimientos
from models.pokemones_mov_huevo import pokemones_mov_huevo
from models.pokemones_mov_lvlup import pokemones_mov_lvlup
from models.pokemones_mov_maquina import pokemones_mov_maquina

lista_huevo_nombre_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/egg_group_prose.csv")
lineas_type_efficacy_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/type_efficacy.csv")
lineas_stats_csv = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_stats.csv")
lineas_pokemon_csv=obtener_lineas('/home/fede/tp2/tp2_parte1/archivos_csv/pokemon.csv')
lineas_pokemon_types_csv=obtener_lineas('/home/fede/tp2/tp2_parte1/archivos_csv/pokemon_types.csv')
lineas_type_names_csv=obtener_lineas('/home/fede/tp2/tp2_parte1/archivos_csv/type_names.csv')
lineas_habilidades_pokemon = obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/pokemon_abilities.csv")
lineas_huevos_pokemon= obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/pokemon_egg_groups.csv")
lineas_habilidades= obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/ability_names.csv")
lineas_naturalezas=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/natures.csv")
lineas_nombres_naturalezas=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/nature_names.csv")
lineas_movimientos=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/moves.csv")
lineas_generation_names=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/generation_names.csv")
lineas_move_dagame_class_prose=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv")
lineas_move_effect_prose=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv")
lineas_pokemon_moves=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/pokemon_moves.csv")
lineas_types_csv=obtener_lineas("/home/fede/tp2/tp2_parte1/archivos_csv/types.csv")

def obtener_egg_groups(id,indice_huevo):
    species_id = None
    
    for info in lineas_pokemon_csv:
        if int(info[0]) == id:
            species_id = int(info[2]) 
            break

    if species_id is None:
        print("Species ID no encontrado")
        return []

    egg_group_ids = []

    for egg in lineas_huevos_pokemon:
        if int(egg[0]) == species_id:
            egg_group_id = int(egg[1])
            egg_group_ids.append(egg_group_id)
    if indice_huevo == 1 and len(egg_group_ids) < 2:
        return None
    return egg_group_ids[indice_huevo]

def habilidades_pokemons(id, indice_habilidad):
    lista_habilidades = []
    
    for habilidad in lineas_habilidades_pokemon:
        if int(habilidad[0]) == id:
            ability_id = int(habilidad[1])
            lista_habilidades.append(ability_id)

    if indice_habilidad < len(lista_habilidades):
        return lista_habilidades[indice_habilidad]
    else:
        return None


def clases_pokemons(id,indice_clase):
    id_clases=[]
    for linea in lineas_pokemon_types_csv:
        if int(linea[0])==int(id):
            id_clases.append(linea[1])
    if indice_clase == 1 and len(id_clases) < 2:
        return None 
    return id_clases[indice_clase]

def obtener_pokemons():
    lista_pokemones= []
    primer_elemento=0
    segundo_elemento=1 
    contador_id_estadistica=1
    for fila in lineas_pokemon_csv:
        pokemon_id=int(fila[0])
        id_img=fila[0]
        pokemon_a_aniadir=pokemones(id_pokemon=pokemon_id,
                                   nombre=fila[1],
                                   altura=int(fila[3]),
                                   peso=int(fila[4]),
                                   id_clase_1=clases_pokemons(pokemon_id,primer_elemento),
                                   id_clase_2=clases_pokemons(pokemon_id,segundo_elemento),
                                   id_habilidad_1=habilidades_pokemons(pokemon_id,primer_elemento),
                                   id_habilidad_2=habilidades_pokemons(pokemon_id,segundo_elemento),
                                   id_egg_group_1=obtener_egg_groups(pokemon_id,primer_elemento),
                                   id_egg_group_2=obtener_egg_groups(pokemon_id,segundo_elemento),
                                   id_estadisticas=contador_id_estadistica,
                                   imagen="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/" + id_img + ".png")
        contador_id_estadistica=contador_id_estadistica + 1
        lista_pokemones.append(pokemon_a_aniadir)
    return lista_pokemones

def obtener_habilidades():
    lista_habilidades = []
    for fila in lineas_habilidades:
        habilidad_id = int(fila[0])
        nombre_a_aniadir = fila[2]
        if habilidad_id < 10001 and int(fila[1]) == 7:
            habilidad_a_aniadir = habilidades(id_habilidad=habilidad_id, nombre=nombre_a_aniadir)
            lista_habilidades.append(habilidad_a_aniadir)
        elif habilidad_id >= 10001:
            habilidad_a_aniadir = habilidades(id_habilidad=habilidad_id, nombre=nombre_a_aniadir)
            lista_habilidades.append(habilidad_a_aniadir)
    
    return lista_habilidades

def obtener_naturalezas():
    lista_naturalezas = []
    for fila in lineas_nombres_naturalezas:
        if int(fila[1]) == 7:
            naturaleza_id = int(fila[0])
            nombre_a_aniadir = fila[2]
            habilidad_a_aniadir = naturalezas(id_naturalezas=naturaleza_id,
                                              nombre=nombre_a_aniadir)
            lista_naturalezas.append(habilidad_a_aniadir)
    return lista_naturalezas

def obtener_tipo_mov (id_tipo):
    tipo_movimiento = ''
    for linea_tipos in lineas_type_names_csv:
        if (id_tipo == int(linea_tipos[0]) and int(linea_tipos[1]) == 7):
            tipo_movimiento = linea_tipos[2]
    return tipo_movimiento

def obtener_generacion_mov (id_generacion):
    generacion_movimiento = ''
    for linea_generacion in lineas_generation_names:
        if (id_generacion == int(linea_generacion[0]) and int(linea_generacion[1]) == 7):
            generacion_movimiento = linea_generacion[2]
    return generacion_movimiento

def obtener_categoria_mov (id_tipo_danio):
    tipo_danio_movimiento = ''
    for linea_tipo_danio in lineas_move_dagame_class_prose:
        if (id_tipo_danio == int(linea_tipo_danio[0]) and int(linea_tipo_danio[1]) == 7):
            tipo_danio_movimiento = linea_tipo_danio[2]
    return tipo_danio_movimiento

def obtener_efecto_mov (id_efecto, chance_efecto):
    efecto_mov = ''
    for linea_efecto in lineas_move_effect_prose:
        efecto = linea_efecto[2]
        if (id_efecto == int(linea_efecto[0])):
            if '$effect_chance' in efecto:
                efecto_cortado = efecto.split('$effect_chance')
                efecto_mov = efecto_cortado[0] + str(chance_efecto) + efecto_cortado[1]
            else:
                efecto_mov = efecto
    return efecto_mov

def completar_movimiento(linea):
    potencia_final = linea[4]
    precision_final = linea[6]
    usos_final = linea[5]
    chance_efecto_final = linea[11]
    if (potencia_final == ''):
        potencia_final = None
    else:
        potencia_final = int(linea[4])
    if (precision_final == ''):
        precision_final = None
    else:
        precision_final = int(linea[6])
    if (usos_final == ''):
        usos_final = None
    else:
        usos_final = int(linea[5])
    if(chance_efecto_final == ''):
        chance_efecto_final = None
    else:
        chance_efecto_final = int(linea[11])
    
    movimiento = movimientos(id_movimiento=int(linea[0]),
                             nombre=linea[1],
                             tipo = obtener_tipo_mov(int(linea[3])),
                             potencia = potencia_final,
                             precision = precision_final,
                             usos = usos_final,
                             generacion = obtener_generacion_mov(int(linea[2]),),
                             categoria = obtener_categoria_mov(int(linea[9])),
                             effect = obtener_efecto_mov(int(linea[10]), chance_efecto_final))  
    return movimiento

def obtener_movimientos():
    lista_movimientos: list[movimientos] = []
    for linea in lineas_movimientos:
        lista_movimientos.append(completar_movimiento(linea))
    return lista_movimientos

def obtener_movs_huevo():
    lista_movs_huevo = []
    combinaciones_unicas = set()  
    
    for fila in lineas_pokemon_moves:
        if int(fila[3]) == 2:
            id_pokemon = int(fila[0])
            id_movimiento = int(fila[2])
            if (id_pokemon, id_movimiento) not in combinaciones_unicas:
                movimiento_a_aniadir = pokemones_mov_huevo(id_pokemon=id_pokemon,
                                                           id_movimiento=id_movimiento)
                lista_movs_huevo.append(movimiento_a_aniadir)
                combinaciones_unicas.add((id_pokemon, id_movimiento))
    
    return lista_movs_huevo

def obtener_movs_lvlup():
    lista_movs_lvlup = []
    combinaciones_unicas = set()  
    
    for fila in lineas_pokemon_moves:
        if int(fila[3]) == 1:
            id_pokemon = int(fila[0])
            id_movimiento = int(fila[2])
            if (id_pokemon, id_movimiento) not in combinaciones_unicas:
                movimiento_a_aniadir = pokemones_mov_lvlup(id_pokemon=id_pokemon,
                                                           id_movimiento=id_movimiento)
                lista_movs_lvlup.append(movimiento_a_aniadir)
                combinaciones_unicas.add((id_pokemon, id_movimiento))
    
    return lista_movs_lvlup

def obtener_movs_maquina():
    lista_movs_maquina = []
    combinaciones_unicas = set() 
    
    for fila in lineas_pokemon_moves:
        if int(fila[3]) == 4:
            id_pokemon = int(fila[0])
            id_movimiento = int(fila[2])
            if (id_pokemon, id_movimiento) not in combinaciones_unicas:
                movimiento_a_aniadir = pokemones_mov_maquina(id_pokemon=id_pokemon,
                                                             id_movimiento=id_movimiento)
                lista_movs_maquina.append(movimiento_a_aniadir)
                combinaciones_unicas.add((id_pokemon, id_movimiento))
    
    return lista_movs_maquina

def obtener_nombre_clase(id_clase):
    nombre_clase= None
    for nombre in lineas_type_names_csv:
        if (int(nombre[0]) == id_clase and int(nombre[1]) == 7):
            nombre_clase=nombre[2]
    return (nombre_clase)

def obtener_clases():
    lista_clases=[]
    for linea in lineas_types_csv:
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
    for linea in lineas_huevos_pokemon:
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
