from main import app_pokemon, lista_pokemons, lista_equipos, pokemons, equipo, pokemon_equipo, pokemon_equipo_create 
from fastapi.testclient import TestClient
import pytest

client = TestClient(app_pokemon)


@pytest.fixture
def setup_pokemons():
    global lista_pokemons
    lista_pokemons = []
    lista_pokemons.append(pokemons(id=25,nombre='pikachu',
                                   imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png',
                                   clase=["Eléctrico"]))
    lista_pokemons.append(pokemons(id=4,
                                   nombre='charmander',
                                   imagen='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/4.png',
                                   clase=["Fuego"]))


#tests get_root
def test_pagina_principal_resultado_esperado():
    response = client.get("/")
    assert response.status_code == 200

def test_root_contenido_esperado():
    response = client.get("/")
    content= response.json()
    assert content == ["Bienvenido a mi pagina!"]



#test get_pokemons
def test_obtener_pokemons_contiene_pokemons_esperados():
    response = client.get("/pokemons/")
    assert len(response.json()) == 1092

def test_obtener_pokemons_resultado_esperado():
    response = client.get("/pokemons/")
    assert response.status_code == 200



#test get_pokemon_id-pokemon
def test_pokemon_id_no_valida():
    response=client.get("/pokemons/9999")
    assert response.status_code == 404

def test_pokemon_id_valida():
    response=client.get("/pokemons/2")
    assert response.status_code == 200

def test_pokemon_dict_esperado():
    response= client.get("/pokemons/25")
    content= response.json()
    assert len(content.keys()) == 10

def test_pokemon_esperado():
    expected_content = {
        "id": 25,
        "nombre": "pikachu",
        "altura": 0.4,
        "peso": 6.0,
        "clase": ["Eléctrico"],
        "habilidades": ["Elec. Estática", "Pararrayos"],
        "egg_group": ["Campo", "Hada"],
        "estadisticas": ['hp: 35', 'attack: 55', 'defense: 40', 'special-attack: 50', 'special-defense: 50', 'speed: 90', 'Total Stats: 320'],
        "imagen": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png",
        "debilidades": None
    }

    response = client.get("/pokemons/25")
    content = response.json()
    assert content == expected_content



#test get_pokemon_moves_id-move
def test_id_movimiento_no_valida():
    response=client.get("/pokemons/moves/9999")
    assert response.status_code == 404

def test_id_movimiento_valida():
    response=client.get("/pokemons/moves/1")
    assert response.status_code == 200

def test_tamaño_lista_nombres_esperada():
    response=client.get("/pokemons/moves/1")
    content = response.json()
    assert len(content) > 0



#test get_pokemons_id-pokemon_moves
def test_ver_moves_id_pokemon_no_valida():
    response=client.get("/pokemons/9999/moves")
    assert response.status_code == 404

def test_ver_moves_id_pokemon_valida():
    response=client.get("/pokemons/2/moves")
    assert response.status_code == 200

def test_id_pokemon_dict_esperado():
    response=client.get("/pokemons/3/moves")
    content = response.json()
    assert len(content.keys()) == 3



#test delete_pokemons
def test_eliminar_pokemon_status_correcto(setup_pokemons):
    response = client.delete("/pokemons/25")
    assert response.status_code == 200

def test_eliminar_pokemon_quita_pokemon(setup_pokemons):
    response = client.get("/pokemons/")
    assert len(response.json()) == 1091
    for pokemon in response.json():
        assert pokemon["id"] != 25



#test get_moves
def test_get_moves_status_correcto():
    response = client.get("/moves")
    assert response.status_code == 200

def test_get_moves_cantidad_esperada():
    response = client.get("/moves")
    content = response.json()
    assert len(content) > 0
    assert len(content) < 845



#test get_moves_id-move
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



#test delete_pokemons_id-pokemon
def test_eliminar_equipo_valido():
    response = client.delete("/teams/1")
    assert response.status_code == 200
    assert response.json() == "Equipo con ID: 1 eliminado"

def test_eliminar_equipo_invalido():
    response = client.delete("/teams/9999")
    assert response.status_code == 404
    assert response.json() == {'detail': 'Equipo de ID 9999 no existente'}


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


lista_equipos: list[equipo] = [
    equipo(id_equipo=1, nombre='equipo 1', generacion = 1, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[1], lista_pokemones_equipo[2]]),
    equipo(id_equipo=2, nombre='equipo 2', generacion = 2, pokemones = [lista_pokemones_equipo[2]]),
    equipo(id_equipo=3, nombre='equipo 3', generacion = 3, pokemones = [lista_pokemones_equipo[1]]),
    equipo(id_equipo=4, nombre='equipo 4', generacion = 4, pokemones = [lista_pokemones_equipo[0], lista_pokemones_equipo[2]]),
]

#test get_teams
def test_get_teams_status_correcto():
    response = client.get("/teams")
    assert response.status_code == 200

#test get_teams_id
def test_teams_id_no_valida():
    response=client.get("/teams/9999")
    assert response.status_code == 404

def test_teams_id_valida():
    response=client.get("/teams/1")
    assert response.status_code == 200


def test_teams_equipo_esperado():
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



#test create_team
pokemon_prueba = pokemon_equipo_create(id_pokemon_base = 1, ids_movimientos = [43], ids_habilidades = None, EV = {"hp": 90,
    "attack": 110,
    "defense": 70,
    "special-attack": 85,
    "special-defense": 40,
    "speed": 60}, naturaleza = 3)

pokemon_creado= [{'id_pokemon_equipo': 0, 'id_pokemon_base': 1, 'ids_movimientos': [43], 'ids_habilidades': None, 'EV': {'hp': 90, 'attack': 110, 'defense': 70, 'special-attack': 85, 'special-defense': 40, 'speed': 60}, 'estadisticas': None, 'naturaleza': 3}]


def test_post_team():
    datos = {"nombre": "Equipo nuevo", "generacion": 7, "pokemones": [pokemon_prueba.model_dump()]}
    response = client.post("/teams/", json=datos)
    assert response.status_code == 201
    content = response.json()
    assert content["nombre"] == "Equipo nuevo"
    assert content["generacion"] == 7
    assert content["pokemones"] == pokemon_creado
    assert "id_equipo" in content
    assert content["id_equipo"] == len(lista_equipos) - 1


#test delete_team

def test_eliminar_equipo_valido():
    response = client.delete("/teams/1")
    assert response.status_code == 200
    assert response.json() == "Equipo con ID: 1 eliminado"

def test_eliminar_equipo_invalido():
    response = client.delete("/teams/9999")
    assert response.status_code == 404
    assert response.json() == "Equipo de ID 9999 no existente"

#test put_team

def test_actualizar_equipo_valido():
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

def test_actualizar_equipo_invalido():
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
    response = client.put("/teams/1", json=equipo_invalido)

  
    assert response.status_code == 406

def test_actualizacion_valida():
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
    assert response.status_code == 406

def test_actualizacion_no_valida():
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
    assert total_ev>510,f"La suma de los EV es {total_ev} lo cual exede el limite de 510, actualizacion no valida"
    response = client.put("/teams/1", json=equipo_a_actualizar)
    assert response.status_code == 406

#test get_natures
def test_naturalezas_status_correcto():
    response = client.get("/natures/")
    content = response.json()
    assert response.status_code == 200
    assert len(content) == 25