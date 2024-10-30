from functions import obtener_lineas 

pokemon_moves_csv=obtener_lineas('/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon_moves.csv')
pokemon_csv=obtener_lineas('/home/usuario/tp2/tp2_parte1/archivos_csv/pokemon.csv')

def obtener_id_pokemons(id_move,pokemon_moves_csv):
    id_pokemons=[]
    for linea in pokemon_moves_csv:
        if int(linea[2])==id_move and int(linea[0]) not in id_pokemons:
            id_pokemons.append(int(linea[0])) 
    if len(id_pokemons)==0:
        return None
    else:
        return id_pokemons
  
def obtener_nombres_por_movimiento(id_move):
    id_pokemons=obtener_id_pokemons(id_move,pokemon_moves_csv)
    nombres_por_habilidad=[]
    if id_pokemons==None:
        return None
    else:
        for linea in pokemon_csv:
            if int(linea[0]) in id_pokemons:
                nombres_por_habilidad.append(linea[1])
    return nombres_por_habilidad
