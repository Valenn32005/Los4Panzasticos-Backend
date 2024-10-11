
from fastapi import HTTPException, status
from getpokemons import obtener_lineas

    
def obtener_id_pokemons(id_move,pokemon_moves_csv):
    lineas_id_pokemons=obtener_lineas(pokemon_moves_csv)
    id_pokemons=[]
    for linea in lineas_id_pokemons:
        if int(linea[2])==id_move and int(linea[0]) not in id_pokemons:
            id_pokemons.append(int(linea[0]))
    
    if len(id_pokemons)==0:
        return None
    else:
        return id_pokemons
def obtener_nombres_por_movimiento(id_pokemons,pokemon_csv):
    lineas_nombres_pokemons=obtener_lineas(pokemon_csv)
    nombres_por_habilidad=[]
    if id_pokemons==None:
        return None
    else:
        for linea in lineas_nombres_pokemons:
            if int(linea[0]) in id_pokemons:
                nombres_por_habilidad.append([linea[1]])
        return nombres_por_habilidad




def obtener_pokemons_por_movimiento(id_move:int):
    pokemon_moves_csv = "/mnt/c/VSC/TB022/tp2/LosCuatroPanzasticos/pokemon_moves.csv"
    pokemon_csv = "/mnt/c/VSC/TB022/tp2/LosCuatroPanzasticos/pokemon.csv"
    id_pokemons = obtener_id_pokemons(id_move, pokemon_moves_csv)
    
    if id_pokemons is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID de movimiento no valida")
    
    nombres_por_habilidad = obtener_nombres_por_movimiento(id_pokemons, pokemon_csv)
    return nombres_por_habilidad