#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
from pydantic import BaseModel 
from functions import obtener_lineas
from endpoints.ep_moves.get_moves_id import obtener_movimientos
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class pokemons(BaseModel):
    id: int
    nombre: str
    imagen: str
    clase: list[str]

class info_pokemon(BaseModel):
    id: int
    nombre: str
    altura: int | None = None  
    peso: int | None = None  
    clase: list[str] 
    habilidades: list[str] | None = None   
    egg_group: list[str] | None = None  
    estadisticas:list[int] | None = None  
    imagen: str
    debilidades: list[int] | None = None  
    movimientos_lvlup: list[str] | None = None
    movimientos_huevo: list[str] | None = None
    movimientos_maquina: list[str] | None = None 
    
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
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
lista_info_pokemon = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv")
lista_habilidades_pokemon = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_abilities.csv")
lista_stats_pokemon = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_stats.csv")
lista_pokemon_tipo = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_types.csv")
lista_tipo_nombres = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv")
lista_tipo_habilidades = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/ability_names.csv")
lista_tipo_stats = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/stats.csv")
lista_huevos_pokemon= obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_egg_groups.csv")
lista_huevacos = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/egg_group_prose.csv")
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
id = 1

def obtener_nombre_habilidad(ability_id, local_language_id):
    for habilidad in lista_tipo_habilidades:
        if (int(habilidad[0]) == ability_id and 
            int(habilidad[1]) == local_language_id):
            return habilidad[2]
    return None

def obtener_nombre_stats(stat_id, local_language_id):
    for stat in lista_tipo_stats:
        if int(stat[0]) == stat_id:
            return stat[2]
    return None

def obtener_grupo_huevo(id, local_language_id):
    species_id = None
    
    for info in lista_info_pokemon:
        if int(info[0]) == id:
            species_id = int(info[2]) 
            break

    if species_id is None:
        print("Species ID no encontrado")
        return []

    egg_group_ids = []

    for huevaco in lista_huevos_pokemon:
        if int(huevaco[0]) == species_id:
            egg_group_id = int(huevaco[1])
            egg_group_ids.append(egg_group_id)

    grupos_huevo_nombres = []
    for egg_group_id in egg_group_ids:
        for grupo in lista_huevacos:
            if int(grupo[0]) == egg_group_id and int(grupo[1]) == local_language_id:
                grupos_huevo_nombres.append(grupo[2])  

    return grupos_huevo_nombres

##########################################################################################
lista_tipos = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/types.csv")
lista_efficacy = obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/type_efficacy.csv")
###########################################################################################
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def obtener_id_nombre_movimiento(moves_csv, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv):
    lista_movimientos=obtener_movimientos(moves_csv, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv)
    lista_id_nombres_movimientos= []
    for movimiento in lista_movimientos:
        lista_id_nombres_movimientos.append(movimiento.id)
        lista_id_nombres_movimientos.append(movimiento.nombre)
    return lista_id_nombres_movimientos

lista_movimientos=obtener_id_nombre_movimiento("/home/usuario/tp2/tp2_parte1/archivos_csv/moves.csv",
                               "/home/usuario/tp2/tp2_parte1/archivos_csv/type_names.csv",
                               "/home/usuario/tp2/tp2_parte1/archivos_csv/generation_names.csv",
                               "/home/usuario/tp2/tp2_parte1/archivos_csv/move_damage_class_prose.csv",
                               "/home/usuario/tp2/tp2_parte1/archivos_csv/move_effect_prose.csv")
lista_movs_formatolista=[]
for moves in range(0,len(lista_movimientos),2):
    lista_movs_formatolista.append([lista_movimientos[moves], lista_movimientos[moves + 1]])

def obtener_movs_lvl(lista_movimientos,lista_pokemon_moves):
    lista_movs= []
    
    id_a_nombre={int(mov[0]): mov[1] for mov in lista_movimientos}

    for linea in lista_pokemon_moves:
           id_movimiento= int(linea[2])
           nombre_movimiento = id_a_nombre[id_movimiento]
           if nombre_movimiento not in lista_movs:
                lista_movs.append(id_a_nombre[id_movimiento])
    return lista_movs

def obtener_movs_egg(lista_movimientos,lista_pokemon_moves):
    lista_movs= []
    
    id_a_nombre={int(mov[0]): mov[1] for mov in lista_movimientos}

    for linea in lista_pokemon_moves:
           id_movimiento= int(linea[2])
           nombre_movimiento = id_a_nombre[id_movimiento]
           if nombre_movimiento not in lista_movs:
                lista_movs.append(id_a_nombre[id_movimiento])
    return lista_movs

def obtener_movs_tm(lista_movimientos,lista_pokemon_moves):
    lista_movs= []
    
    id_a_nombre={int(mov[0]): mov[1] for mov in lista_movimientos}

    for linea in lista_pokemon_moves:
           id_movimiento= int(linea[2])
           nombre_movimiento = id_a_nombre[id_movimiento]
           if nombre_movimiento not in lista_movs:
                lista_movs.append(id_a_nombre[id_movimiento])
    return lista_movs

def obtener_move_lvl_por_pokemon(id_pokemon):
    from main import lista_pokemons
    lineas_moves=obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_moves.csv")
    lineas_moves_filtradas= []
    for pokemon in lista_pokemons:
        if pokemon.id == id_pokemon:
            for linea in lineas_moves:
                if linea[0]==str(id_pokemon) and linea[3]=='1':
                    lineas_moves_filtradas.append(linea)
            movimientos_lvl=obtener_movs_lvl(lista_movs_formatolista,lineas_moves_filtradas)
            return movimientos_lvl
    return None

def obtener_move_egg_por_pokemon(id_pokemon):
    from main import lista_pokemons
    lineas_moves=obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_moves.csv")
    lineas_moves_filtradas= []
    for pokemon in lista_pokemons:
        if pokemon.id == id_pokemon:
            for linea in lineas_moves:
                if linea[0]==str(id_pokemon) and linea[3]=='2':
                    lineas_moves_filtradas.append(linea)
            movimientos_egg=obtener_movs_egg(lista_movs_formatolista,lineas_moves_filtradas)
            if len(movimientos_egg)==0:
                return None
            else:
                return movimientos_egg
    return None

def obtener_move_tm_por_pokemon(id_pokemon):
    from main import lista_pokemons
    lineas_moves=obtener_lineas("/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_moves.csv")
    lineas_moves_filtradas= []
    for pokemon in lista_pokemons:
        if pokemon.id == id_pokemon:
            for linea in lineas_moves:
                if linea[0]==str(id_pokemon) and linea[3]=='4':
                    lineas_moves_filtradas.append(linea)
            movimientos_tm=obtener_movs_tm(lista_movs_formatolista,lineas_moves_filtradas)
            return movimientos_tm
    return None

def obtener_debilidades(pokemon_id):
    tipos=[]
    debilidades=[]
    for linea in lista_pokemon_tipo:
        if int(linea[0]) == int(pokemon_id):
            tipos.append(linea[1])
    for linea in lista_efficacy:
        if linea[1] in tipos and int(linea[2]) > 100:
            debilidades.append(int(linea[0]))
    return debilidades
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def obtener_pokemon(id):
    from main import lista_pokemons
    local_language_id = 7
    pokemon_a_mostrar = None

    for pokemon in lista_pokemons:
        if pokemon.id == id:
            pokemon_a_mostrar = info_pokemon(
                id=pokemon.id,
                nombre=pokemon.nombre,
                imagen=pokemon.imagen,
                clase=pokemon.clase
            )
            break

    if not pokemon_a_mostrar:
        print("Pokemon no encontrado")
        return None

    for info in lista_info_pokemon:
        if int(info[0]) == id:
            try:
                peso = int(info[4]) / 10
                altura = int(info[3]) / 10
                pokemon_a_mostrar.peso = peso
                pokemon_a_mostrar.altura = altura
            except (IndexError, ValueError) as e:
                print(f"Error al obtener peso y altura: {e}")
            break

    lista_habilidades = []
    for habilidad in lista_habilidades_pokemon:
        if int(habilidad[0]) == id:
            ability_id = int(habilidad[1])
            nombre_habilidad = obtener_nombre_habilidad(ability_id, local_language_id)
            if nombre_habilidad:
                lista_habilidades.append(nombre_habilidad)

    pokemon_a_mostrar.habilidades = lista_habilidades

    lista_stats = []
    total_stats = 0

    for stat in lista_stats_pokemon:
        if int(stat[0]) == id:
            stat_id = int(stat[1])
            base_stat = int(stat[2])
            nombre_stat = obtener_nombre_stats(stat_id, local_language_id)
            if nombre_stat:
                lista_stats.append(f"{nombre_stat}: {base_stat}")
                total_stats += base_stat  
    lista_stats.append(f"Total Stats: {total_stats}")
    pokemon_a_mostrar.estadisticas = lista_stats

    debilidades_a_agregar=obtener_debilidades(id)
    pokemon_a_mostrar.debilidades=debilidades_a_agregar
    grupos_huevo = obtener_grupo_huevo(id, local_language_id)
    pokemon_a_mostrar.egg_group = grupos_huevo
    moves_lvl_pokemon= obtener_move_lvl_por_pokemon(id)
    moves_egg_pokemon= obtener_move_egg_por_pokemon(id)
    moves_tm_pokemon= obtener_move_tm_por_pokemon(id)
    pokemon_a_mostrar.movimientos_lvlup=moves_lvl_pokemon
    pokemon_a_mostrar.movimientos_huevo=moves_egg_pokemon
    pokemon_a_mostrar.movimientos_maquina=moves_tm_pokemon
    return pokemon_a_mostrar

