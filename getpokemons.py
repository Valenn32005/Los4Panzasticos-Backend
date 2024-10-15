import csv
from pydantic import BaseModel
from functions import obtener_lineas

class pokemons(BaseModel):
    id: int
    nombre: str
    imagen: str
    clase: list[str]

class movimientos(BaseModel):
    id: int
    nombre: str
    tipo: list[str]
    potencia: int
    precision: int
    usos: int
    generacion: str
    categoria: str
    efecto: str

def clases_pokemons(id,pokemon_types_csv,type_names_csv):
    lineas_tipos=obtener_lineas(pokemon_types_csv)
    lineas_nombres_tipos=obtener_lineas(type_names_csv)
    id_clases=[]
    clases=[]
    for linea in lineas_tipos:
        if int(linea[0])==int(id):
            id_clases.append(linea[1])
    for linea in lineas_nombres_tipos:
        for id in id_clases:
            if id == linea[0] and int(linea[1])==7:
                clases.append(linea[2])
    return sorted(clases, reverse=False)

def obtener_pokemons(pokemon_csv,pokemon_types_csv,type_names_csv):
    pokemones: list[pokemons] = [] 
    lineas_pokemon=obtener_lineas(pokemon_csv)
    for fila in lineas_pokemon:
        id_img = fila[0]
        pokemon=pokemons(id=int(fila[0]),nombre=fila[1],imagen="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/" + id_img + ".png",clase=clases_pokemons(fila[0],pokemon_types_csv,type_names_csv))
        pokemones.append(pokemon)
    return pokemones
