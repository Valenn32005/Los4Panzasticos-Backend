from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from main import lista_pokemons

def eliminar_pokemon_por_id(pokemon_id: int):
    global lista_pokemons
    for pokemon in lista_pokemons:
        if pokemon.id==pokemon_id:
            lista_pokemons.remove(pokemon)
            return{"mensaje":f"Pokemon de ID {pokemon_id} eliminado"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Pokemon de ID {pokemon_id} no existente")
        
