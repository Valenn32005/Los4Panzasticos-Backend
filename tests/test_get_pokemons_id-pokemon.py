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

def test_pokemon_id_no_valida(setup_pokemons):
    response=client.get("/pokemons/9999")
    assert response.status_code == 404

def test_pokemon_id_valida(setup_pokemons):
    response=client.get("/pokemons/4")
    assert response.status_code == 200

def test_pokemon_dict_esperado(setup_pokemons):
    response= client.get("/pokemons/25")
    content= response.json()
    assert len(content.keys()) == 10

def test_pokemon_esperado(setup_pokemons):
    expected_content = {
        "id": 25,
        "nombre": "pikachu",
        "altura": 0.4,
        "peso": 6.0,
        "clase": ["Eléctrico"],
        "habilidades": ["Elec. Estática", "Pararrayos"],
        "egg_group": ["Campo", "Hada"],
        "estadisticas": ['hp: 35', 'attack: 55', 'defense: 40', 'special-attack: 50', 'special-defense: 50', 'speed: 90', 'Total Stats: 320'],
        "imagen": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png",
        "debilidades": None
    }

    response = client.get("/pokemons/25")
    content = response.json()
    assert content == expected_content