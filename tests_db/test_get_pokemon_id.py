import pytest, sys, os
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from fastapi.testclient import TestClient

sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from models.pokemons import pokemones
from models.pokemones_mov_huevo import pokemones_mov_huevo
from models.pokemones_mov_lvlup import pokemones_mov_lvlup
from models.pokemones_mov_maquina import pokemones_mov_maquina
from models.estadisticas import estadisticas
from models.clase import clases
from models.movimientos import movimientos
from models.egg_group import egg_group 
from models.habilidades import habilidades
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
def setup_clases(session):
    clases_data = [
        clases(id_clase=1, nombre='Eléctrico'),
        clases(id_clase=2, nombre='Fuego')
    ]
    session.add_all(clases_data)
    session.commit()
    

@pytest.fixture
def setup_habilidades(session):
    habilidades_data = [
        habilidades(id_habilidad=1, nombre="Elec. Estática"),
        habilidades(id_habilidad=2, nombre="Pararrayos")
    ]
    session.add_all(habilidades_data)
    session.commit()


@pytest.fixture
def setup_egg_group(session):
    egg_group_data = [
        egg_group(id_egg=1, nombre="Campo"),
        egg_group(id_egg=2, nombre="Hada")
    ]
    session.add_all(egg_group_data)
    session.commit()
    

@pytest.fixture
def setup_estadisticas(session):
    stats_data = [
        estadisticas(id_estadisticas=1, hp=35, attack=55, defense=40, special_attack=50, special_defense=50, speed=90)
    ]
    session.add_all(stats_data)
    session.commit()
    

@pytest.fixture
def setup_movimientos(session):
    movs_data = [
        pokemones_mov_huevo(id_pokemon=25, id_movimiento=1),
        pokemones_mov_lvlup(id_pokemon=25, id_movimiento=1),
        pokemones_mov_maquina(id_pokemon=25, id_movimiento=1),
        movimientos(id_movimiento=1, nombre="impactrueno", tipo="electrico", potencia=90, precision=100, usos=15, generacion=1, categoria="especial", effect="paralizar")
    ]
    session.add_all(movs_data)
    session.commit()


@pytest.fixture
def setup_pokemons(session, setup_clases, setup_habilidades, setup_egg_group, setup_estadisticas, setup_movimientos):
    pokemons_data = [
        pokemones(id_pokemon=25, nombre='pikachu', altura=4, peso=60, imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png', id_clase_1=1, id_clase_2=2, id_habilidad_1=1, id_habilidad_2=2, id_egg_group_1=1, id_egg_group_2=2, id_estadisticas=1)
    ]
    session.add_all(pokemons_data)
    session.commit()
    
def test_pokemon_esperado(session: Session, client: TestClient,setup_pokemons):
    expected_content = {
        "nombre": "pikachu",
        "altura": 4,
        "peso": 60,
        "imagen": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png",
        "id_pokemon": 25,
        "clase_1": {'nombre': 'Eléctrico',},
        "clase_2": {'nombre': 'Fuego',},
        "egg_group_1": {'nombre': "Campo",},
        "egg_group_2": {'nombre': "Hada",},
        "stats": {
            "hp": 35,
            "attack": 55,
            "defense": 40,
            "special_attack": 50,
            "special_defense": 50,
            "speed": 90,
        },
        "habilidad_1": {'nombre': 'Elec. Estática',},
        'habilidad_2': {'nombre': 'Pararrayos',},
        "mov_tipo_huevo": [{"nombre": "impactrueno", "tipo": 'electrico', "potencia": 90, "precision": 100, "usos": 15, "generacion": 1, "categoria": "especial", "effect": "paralizar"}],
        "mov_tipo_maquina": [{"nombre": "impactrueno", "tipo": 'electrico', "potencia": 90, "precision": 100, "usos": 15, "generacion": 1, "categoria": "especial", "effect": "paralizar"}],
        "mov_tipo_lvlup": [{"nombre": "impactrueno", "tipo": 'electrico', "potencia": 90, "precision": 100, "usos": 15, "generacion": 1, "categoria": "especial", "effect": "paralizar"}],
    }
    response = client.get("/pokemons/25")
    content = response.json()
    assert content == expected_content

def test_pokemon_id_no_valida(session: Session, client: TestClient,setup_pokemons):
    response=client.get("/pokemons/9999")
    assert response.status_code == 404

def test_pokemon_id_valida(session: Session, client: TestClient,setup_pokemons):
    response=client.get("/pokemons/25")
    assert response.status_code == 200