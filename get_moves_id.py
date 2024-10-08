import csv 
from pydantic import BaseModel
from getpokemons import obtener_lineas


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

def obtener_tipo_mov (id_tipo, type_names_csv):
    tipo_movimiento = ''
    lineas_mov_tipos = obtener_lineas(type_names_csv)
    for linea_tipos in lineas_mov_tipos:
        if (id_tipo == int(linea_tipos[0]) and int(linea_tipos[1]) == 7):
            tipo_movimiento = linea_tipos[2]
    return tipo_movimiento

def obtener_generacion_mov (id_generacion, generation_names_csv):
    generacion_movimiento = ''
    lineas_mov_generacion = obtener_lineas(generation_names_csv)
    for linea_generacion in lineas_mov_generacion:
        if (id_generacion == int(linea_generacion[0]) and int(linea_generacion[1]) == 7):
            generacion_movimiento = linea_generacion[2]
    return generacion_movimiento

def obtener_categoria_mov (id_tipo_danio, move_damage_class_prose_csv):
    tipo_danio_movimiento = ''
    lineas_mov_tipo_danio = obtener_lineas(move_damage_class_prose_csv)
    for linea_tipo_danio in lineas_mov_tipo_danio:
        if (id_tipo_danio == int(linea_tipo_danio[0]) and int(linea_tipo_danio[1]) == 7):
            tipo_danio_movimiento = linea_tipo_danio[2]
    return tipo_danio_movimiento

def obtener_efecto_mov (id_efecto, chance_efecto, move_effect_prose_csv):
    efecto_mov = ''
    lineas_mov_efecto = obtener_lineas(move_effect_prose_csv)
    for linea_efecto in lineas_mov_efecto:
        efecto = linea_efecto[2]
        if (id_efecto == int(linea_efecto[0])):
            if '$effect_chance' in efecto:
                efecto_cortado = efecto.split('$effect_chance')
                efecto_mov = efecto_cortado[0] + str(chance_efecto) + efecto_cortado[1]
            else:
                efecto_mov = efecto
    return efecto_mov

def completar_movimiento(linea, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv):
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
    
    movimiento = movimientos(id=int(linea[0]), nombre=linea[1], tipo = obtener_tipo_mov(int(linea[3]), type_names_csv), potencia = potencia_final, precision = precision_final, usos = usos_final, generacion = obtener_generacion_mov(int(linea[2]), generation_names_csv), categoria = obtener_categoria_mov(int(linea[9]), move_damage_class_prose_csv), efecto = obtener_efecto_mov(int(linea[10]), chance_efecto_final, move_effect_prose_csv))  
    return movimiento

def obtener_movimiento(id_mov_requerido, moves_csv, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv):
    lineas_movimientos = obtener_lineas(moves_csv)
    for linea in lineas_movimientos:
        if (id_mov_requerido == int(linea[0])):
            return completar_movimiento(linea, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv)

def obtener_movimientos(moves_csv, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv):
    lista_mov: list[movimientos] = []
    lineas_movimientos = obtener_lineas(moves_csv)
    for linea in lineas_movimientos:
        lista_mov.append(completar_movimiento(linea, type_names_csv, generation_names_csv, move_damage_class_prose_csv, move_effect_prose_csv))
    return lista_mov