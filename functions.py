import csv

def obtener_lineas(nombre_archivo):
    with open(nombre_archivo, mode='r', newline='', encoding='utf-8') as nombres_pokemon:
        lector = csv.reader(nombres_pokemon)
        lineas = list(lector)
        lineas.pop(0)
    return lineas
