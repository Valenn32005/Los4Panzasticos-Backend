from main import app_pokemon
from fastapi.testclient import TestClient

client = TestClient(app_pokemon)

def test_get_moves_status_correcto():
    response = client.get("/moves")
    assert response.status_code == 200

def test_get_moves_cantidad_esperada():
    response = client.get("/moves")
    content = response.json()
    assert len(content) > 0
    assert len(content) < 845