import main
from main import app_pokemon,equipo,pokemon_equipo
from fastapi.testclient import TestClient
import pytest

client = TestClient(app_pokemon)

@pytest.fixture
def setup_teams(monkeypatch):
    lista_pokemones_equipo: list[pokemon_equipo] = [
        pokemon_equipo(id_pokemon_equipo = 1, id_pokemon_base = 25, ids_movimientos = [23,64], ids_habilidades = None, EV = {"hp": 100,
            "attack": 120,
            "defense": 80,
            "special-attack": 60,
            "special-defense": 50,
            "speed": 40}, estadisticas = None, naturaleza = 2),

        pokemon_equipo(id_pokemon_equipo = 2, id_pokemon_base = 1, ids_movimientos = [43], ids_habilidades = None, EV = {"hp": 90,
            "attack": 110,
            "defense": 70,
            "special-attack": 85,
            "special-defense": 40,
            "speed": 60}, estadisticas = None, naturaleza = 3),

        pokemon_equipo(id_pokemon_equipo = 3, id_pokemon_base = 10, ids_movimientos = [23, 1, 2], ids_habilidades = None, EV = {"hp": 130,
            "attack": 100,
            "defense": 90,
            "special-attack": 50,
            "special-defense": 40,
            "speed": 60}, estadisticas = None, naturaleza = 5)
]
    nueva_lista_teams=[
            equipo(id_equipo=1, nombre='equipo 1', generacion = 1, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[1], lista_pokemones_equipo[2]]),
            equipo(id_equipo=2, nombre='equipo 2', generacion = 2, pokemones = [lista_pokemones_equipo[2]]),
            equipo(id_equipo=3, nombre='equipo 3', generacion = 3, pokemones = [lista_pokemones_equipo[1]]),
            equipo(id_equipo=4, nombre='equipo 4', generacion = 4, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[2]]),
]
    monkeypatch.setattr(main,'lista_equipos',nueva_lista_teams)

    yield

def test_teams_id_no_valida(setup_teams):
    response=client.get("/teams/9999")
    assert response.status_code == 404

def test_teams_id_valida(setup_teams):
    response=client.get("/teams/3")
    assert response.status_code == 200


def test_teams_equipo_esperado(setup_teams):
    expected_content = {
        "id_equipo": 2,
        "nombre": "equipo 2",
        "generacion": 2,
        "pokemones": [
            {
                "id_pokemon_equipo": 3,
                "id_pokemon_base": 10,
                "ids_movimientos": [23, 1, 2],
                "ids_habilidades": [19, 50],
                "EV": {
                    "hp": 130,
                    "attack": 100,
                    "defense": 90,
                    "special-attack": 50,
                    "special-defense": 40,
                    "speed": 60
                },
                "estadisticas": [
                    "hp: 175",
                    "attack: 130",
                    "defense: 125",
                    "special-attack: 70",
                    "special-defense: 60",
                    "speed: 105"
                ],
                "naturaleza": 5
            }
        ]
    }
    response = client.get("/teams/2")
    content = response.json()
    assert content == expected_content