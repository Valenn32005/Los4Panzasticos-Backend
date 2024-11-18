import pytest, sys, os
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from fastapi.testclient import TestClient

sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from models.movimientos import movimientos
from database import get_db
from main import app_pokemon

@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session

    app_pokemon.dependency_overrides[get_db] = get_session_override

    client = TestClient(app_pokemon)
    yield client
    app_pokemon.dependency_overrides.clear()

@pytest.fixture
def setup_movimientos(session):
    movs_data = [      
        movimientos(id_movimiento=1, nombre="impactrueno", tipo="electrico", potencia=90, precision=100, usos=15, generacion=1, categoria="especial", effect="paralizar"),
        movimientos(id_movimeinto=2, nombre="Movimiento_2", tipo="Normal", potencia=10, precision=100, usos=5, generacion=2, categoria="especial", effect= "Efecto_2")
    ]
    session.add_all(movs_data)
    session.commit()

def test_moves_esperados(session: Session, client: TestClient, setup_movimientos):
    expected_content=[
  {
    "nombre": "impactrueno",
    "tipo": "electrico",
    "potencia": 90,
    "precision": 100,
    "usos": 15,
    "generacion": 1,
    "categoria": "especial",
    "effect": "paralizar"
  },
  {
    "nombre": "Movimiento_2",
    "tipo": "Normal",
    "potencia": 10,
    "precision": 100,
    "usos": 5,
    "generacion": 2,
    "categoria": "especial",
    "effect": "Efecto_2"
  }
    ]
    response = client.get("/moves/")
    content = response.json()
    assert content == expected_content

def test_get_moves_status_correcto(session: Session, client: TestClient,setup_movimientos):
    response = client.get("/moves")
    assert response.status_code == 200

def test_get_moves_cantidad_esperada(session: Session, client: TestClient,setup_movimientos):
    response = client.get("/moves")
    content = response.json()
    assert len(content) == 2