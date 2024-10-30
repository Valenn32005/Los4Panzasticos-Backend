from main import app_pokemon
from fastapi.testclient import TestClient


client = TestClient(app_pokemon)


def test_id_movimiento_no_valida():
    response=client.get("/pokemons/moves/9999")
    assert response.status_code == 404

def test_id_movimiento_valida():
    response=client.get("/pokemons/moves/4")
    assert response.status_code == 200

def test_tamaño_lista_nombres_esperada():
    response=client.get("/pokemons/moves/1")
    content = response.json()
    assert len(content) > 0