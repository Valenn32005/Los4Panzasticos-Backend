from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from main import lista_pokemons

app_pokemon = FastAPI()

@app_pokemon.delete("/pokemon/{pokemon_id}", status_code=status.HTTP_200_OK)
def eliminar_pokemon_por_id(pokemon_id: int):
    global lista_pokemons
    pokemon_existente = next((pokemon for pokemon in lista_pokemons if pokemon.id == pokemon_id), None)
    if pokemon_existente is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pokémon no encontrado")

    lista_pokemons = [pokemon for pokemon in lista_pokemons if pokemon.id != pokemon_id]
    return {"message": f"Pokémon con ID {pokemon_id} eliminado."}
