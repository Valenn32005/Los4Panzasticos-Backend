from main import app_pokemon
from fastapi.testclient import TestClient

client = TestClient(app_pokemon)

def test_moves_id_no_valida():
    response=client.get("/moves/9999")
    assert response.status_code == 404

def test_moves_id_valida():
    response=client.get("/moves/2")
    assert response.status_code == 200

def test_moves_dict_esperado():
    response= client.get("/moves/1")
    content= response.json()
    assert len(content.keys()) == 9
    
def test_moves_move_esperado():
    expected_content = {
        "id": 1,
        "nombre": "pound",
        "tipo": "Normal",
        "potencia": 40,
        "precision": 100,
        "usos": 35,
        "generacion": "Generación I",
        "categoria": "físico",
        "efecto": "Inflicts regular damage with no additional effect."
        }
    response = client.get("/moves/1")
    content = response.json()
    assert content == expected_content