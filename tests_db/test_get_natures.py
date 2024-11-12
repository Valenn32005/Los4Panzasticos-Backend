import pytest, sys, os
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from fastapi.testclient import TestClient

sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from models.naturalezas import naturalezas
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
#--------------------------------------------------------------------------------------------------------------
@pytest.fixture
def setup_natures(session):
    natures_data = [
        naturalezas(id_naturalezas=1, nombre='Fuerte'),
        naturalezas(id_naturalezas=2, nombre="Osada")
    ]
    session.add_all(natures_data)
    session.commit()

    
def test_naturalezas_esperadas(session: Session, client: TestClient,setup_natures):
    expected_content = [{
    "nombre": "Fuerte",
    "id_naturalezas": 1
  },{
    "nombre": "Osada",
    "id_naturalezas": 2}]
    response = client.get("/natures/")
    content = response.json()
    assert content == expected_content

def test_cantidad_naturalezas_esperada(session: Session, client: TestClient,setup_natures):
    response = client.get("/natures/")
    content = response.json()
    assert len(content) == 2