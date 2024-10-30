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

def test_actualizar_equipo_valido(setup_teams):
    equipo_a_actualizar = {
        "id_equipo": 1,
        "nombre": "Equipo Actualizado",
        "generacion": 1,
        "pokemones": [
            {
                "id_pokemon_equipo": 1,
                "id_pokemon_base": 25,
                "ids_movimientos": [1, 2, 3, 4],
                "ids_habilidades": [19],
                "EV": {"hp": 252, "attack": 252, "defense": 4},
                "naturaleza": 2
            }
        ]
    }
    response = client.put("/teams/1", json=equipo_a_actualizar)
    assert response.status_code == 200
    assert response.json()["nombre"] == "Equipo Actualizado"

def test_actualizar_equipo_invalido(setup_teams):
    equipo_invalido = {
        "id_equipo": 0,
        "nombre": "ss",  
        "generacion": 1,
        "pokemones": [
            {
                "id_pokemon_equipo": 1,
                "id_pokemon_base": 25,
                "ids_movimientos": [1, 2, 3, 4],
                "ids_habilidades": [19],
                "EV": {"hp": 252, "attack": 252, "defense": 4},
                "naturaleza": 2
            }
        ]
    }
    response = client.put("/teams/0", json=equipo_invalido)

  
    assert response.status_code == 406

def test_actualizacion_valida(setup_teams):
    equipo_a_actualizar = {
        "id_equipo": 1,
        "nombre": "Equipo Actualizado",
        "generacion": 1,
        "pokemones": [
            {
                "id_pokemon_equipo": 1,
                "id_pokemon_base": 25,
                "ids_movimientos": [1, 2, 3, 4],
                "ids_habilidades": [19],
                "EV": {"hp": 252, "attack": 252, "defense": 4},
                "naturaleza": 2
            }
        ]
    }
    ev_valores=equipo_a_actualizar["pokemones"][0]["EV"]

    total_ev=sum(ev_valores.values())
    assert total_ev<=510
    response = client.put("/teams/1", json=equipo_a_actualizar)
    assert response.status_code == 200

def test_actualizacion_no_valida(setup_teams):
    equipo_a_actualizar = {
        "id_equipo": 1,
        "nombre": "Equipo Actualizado",
        "generacion": 1,
        "pokemones": [
            {
                "id_pokemon_equipo": 1,
                "id_pokemon_base": 25,
                "ids_movimientos": [1, 2, 3, 4],
                "ids_habilidades": [19],
                "EV": {"hp": 400, "attack": 252, "defense": 4},
                "naturaleza": 2
            }
        ]
    }
    ev_valores=equipo_a_actualizar["pokemones"][0]["EV"]

    total_ev=sum(ev_valores.values())
    assert total_ev>510
    response = client.put("/teams/1", json=equipo_a_actualizar)
    assert response.status_code == 406