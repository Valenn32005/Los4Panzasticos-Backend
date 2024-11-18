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
from models.naturalezas import naturalezas
from models.pokemon_equipo import pokemon_equipo
from models.equipo import equipo
from models.ev import ev
from models.equipo_integrantes import equipo_integrantes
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
        movimientos(id_movimiento=1, nombre="impactrueno", tipo="electrico", potencia=90, precision=100, usos=15, generacion=1, categoria="especial", effect="paralizar"),
        movimientos(id_movimeinto=2, nombre="Movimiento_2", tipo="Normal", potencia=10, precision=100, usos=5, generacion=2, categoria="especial", effect= "Efecto_2")
    ]
    session.add_all(movs_data)
    session.commit()

@pytest.fixture
def setup_natures(session):
    natures_data = [
        naturalezas(id_naturalezas=1, nombre='Fuerte'),
        naturalezas(id_naturalezas=2, nombre="Osada")
    ]
    session.add_all(natures_data)
    session.commit()

@pytest.fixture
def setup_evs(session):
    evs_data=[
        ev(hp= 10, attack= 10, defense= 10, special_attack= 10, special_defense=10, speed= 10, id_EV=1),
        ev(hp= 5, attack= 5, defense= 5, special_attack= 5, special_defense=5, speed= 0, id_EV=2)
    ]
    session.add_all(evs_data)
    session.commit()

@pytest.fixture
def setup_teams(session):
    teams_data=[
        equipo(nombre='Equipo 1',generacion=9,id_equipo=1),
        equipo(nombre='Equipo 2',generacion=9,id_equipo=2)
    ]
    session.add_all(teams_data)
    session.commit()

@pytest.fixture
def setup_pokemons(session, setup_clases, setup_habilidades, setup_egg_group, setup_estadisticas, setup_movimientos):
    pokemons_data = [
        pokemones(id_pokemon=25, nombre='pikachu', altura=4, peso=60, imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png', id_clase_1=1, id_clase_2=2, id_habilidad_1=1, id_habilidad_2=2, id_egg_group_1=1, id_egg_group_2=2, id_estadisticas=1),
        pokemones(id_pokemon=1, nombre='Bulbasaur', altura=4, peso=60, imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/1.png', id_clase_1=1, id_clase_2=2, id_habilidad_1=1, id_habilidad_2=2, id_egg_group_1=1, id_egg_group_2=2, id_estadisticas=1)
    ]
    session.add_all(pokemons_data)
    session.commit()

@pytest.fixture
def setup_pokemon_members(session,setup_pokemons,setup_natures):
    pokemon_members_data=[
        pokemon_equipo(id_pokemon_base=25,id_pokemon_equipo=1,id_movimiento_1=1,id_ev=2,id_naturaleza=1),
        pokemon_equipo(id_pokemon_base=1,id_pokemon_equipo=2,id_movimiento_1=2,id_ev=2,id_naturaleza=1),
        pokemon_equipo(id_pokemon_base=1,id_pokemon_equipo=3,id_movimiento_1=2,id_ev=1,id_naturaleza=1),
    ]
    session.add_all(pokemon_members_data)
    session.commit()

@pytest.fixture
def setup_members(session,setup_pokemon_members,setup_teams):
    members_data=[
        equipo_integrantes(id_equipo=1,id_pokemon_equipo=2),
        equipo_integrantes(id_equipo=2,id_pokemon_equipo=3)
    ]
    session.add_all(members_data)
    session.commit()

def test_equipos_esperados(client: TestClient,setup_members,setup_evs):
    response = client.get("/teams")
    expected_data = [
        {
            "id_equipo": 1,
            "nombre": "Equipo 1",
            "generacion": 9,
         'pokemons_equipo': [
             {
                 'id_pokemon_base': 1,
                 'id_pokemon_equipo': 2,
                 'pokemon_base': {
                     'altura': 4,
                     'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/1.png',
                     'nombre': 'Bulbasaur',
                     'peso': 60,
                 },
             },
         ],
        },
        {
            "id_equipo": 2,
            "nombre": "Equipo 2",
            "generacion": 9,
         'pokemons_equipo': [
             {
                 'id_pokemon_base': 1,
                 'id_pokemon_equipo': 3,
                 'pokemon_base': {
                     'altura': 4,
                     'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/1.png',
                     'nombre': 'Bulbasaur',
                     'peso': 60,
                 },
             },
         ],

        }
    ]
    assert response.status_code == 200
    assert response.json() == expected_data

def test_equipo_sin_integrantes(client: TestClient, setup_teams):
    response = client.get("/teams")
    expected_data = [
        {
            "id_equipo": 1,
            "nombre": "Equipo 1",
            "generacion": 9,
            'pokemons_equipo': []
        },
        {
            "id_equipo": 2,
            "nombre": "Equipo 2",
            "generacion": 9,
            'pokemons_equipo': []
        }
    ]
    assert response.status_code == 200
    assert response.json() == expected_data

def test_equipo_invalido(client: TestClient):
    response = client.get("/teams/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "No existe el equipo"}

def test_equipo_valido(client: TestClient,setup_members,setup_evs):
    response = client.get('/teams/1')
    expected_data = {
      'generacion': 9,
      'nombre': 'Equipo 1',
      'pokemons_equipo': [
          {
              'evs': {
                  'attack': 5,
                  'defense': 5,
                  'hp': 5,
                  'special_attack': 5,
                  'special_defense': 5,
                  'speed': 0,
              },
              'id_pokemon_base': 1,
              'id_pokemon_equipo': 2,
              'movimiento_1': {
                  'categoria': 'especial',
                  'effect': 'Efecto_2',
                  'generacion': 2,
                  'nombre': 'Movimiento_2',
                  'potencia': 10,
                  'precision': 100,
                  'tipo': 'Normal',
                  'usos': 5,
              },
              'movimiento_2': None,
              'movimiento_3': None,
              'movimiento_4': None,
              'naturaleza': {
                  'id_naturalezas': 1,
                  'nombre': 'Fuerte',
              },
              'pokemon_base': {
                  'altura': 4,
                  'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/1.png',
                  'nombre': 'Bulbasaur',
                  'peso': 60,
              },
          },
      ],
  }

    assert response.status_code == 200
    assert response.json() == expected_data