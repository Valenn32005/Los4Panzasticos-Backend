import main as main
from main import app_pokemon, pokemons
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

def test_obtener_pokemons_contiene_pokemons_esperados(setup_pokemons):
    response = client.get("/pokemons/")
    assert len(response.json()) == 2

def test_obtener_pokemons_resultado_esperado(setup_pokemons):
    response = client.get("/pokemons/")
    assert response.status_code == 200