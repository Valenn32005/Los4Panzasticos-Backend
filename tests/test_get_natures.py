from main import app_pokemon
from fastapi.testclient import TestClient

client = TestClient(app_pokemon)

def test_naturalezas_correcto():
    response = client.get("/natures/")
    content = response.json()
    assert response.status_code == 200
    assert len(content) == 25