import main
from main import app_pokemon,pokemons
from fastapi.testclient import TestClient
import pytest

client = TestClient(app_pokemon)

@pytest.fixture
def setup_pokemons(monkeypatch):
    nueva_lista_pokemons=[
                          pokemons(id=25,nombre='pikachu',imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png',clase=["Eléctrico"]),
                          pokemons(id=4,nombre='charmander',imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/4.png',clase=["Fuego"])
                         ]
    monkeypatch.setattr(main,'lista_pokemons',nueva_lista_pokemons)

    yield

def test_ver_moves_id_pokemon_no_valida(setup_pokemons):
    response=client.get("/pokemons/9999/moves")
    assert response.status_code == 404
    assert response.json() == {'detail': "Id ingresada no valida."}

def test_ver_moves_id_pokemon_valida(setup_pokemons):
    response=client.get("/pokemons/4/moves")
    assert response.status_code == 200

def test_id_pokemon_dict_esperado(setup_pokemons):
    response=client.get("/pokemons/25/moves")
    content = response.json()
    assert len(content.keys()) == 3