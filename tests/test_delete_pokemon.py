import main as main
from main import app_pokemon,pokemons
from fastapi.testclient import TestClient
import pytest

client = TestClient(app_pokemon)

@pytest.fixture(scope='module')
def setup_pokemons():
    main.lista_pokemons=[
                          pokemons(id=25,nombre='pikachu',imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png',clase=["Eléctrico"]),
                          pokemons(id=4,nombre='charmander',imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/4.png',clase=["Fuego"])
                         ]

    yield

def test_eliminar_pokemon_status_correcto(setup_pokemons):
    response = client.delete("/pokemons/25")
    assert response.status_code == 200


def test_eliminar_pokemon_quita_pokemon(setup_pokemons):
    response = client.get("/pokemons/")
    assert len(response.json()) == 1
    for pokemon in response.json():
        assert pokemon["id"] != 25

def test_eliminar_pokemon_erroneo(setup_pokemons):
    response = client.delete("/pokemons/9999")
    assert response.status_code == 404
    assert response.json() == {'detail': 'Pokemon de ID 9999 no existente'}