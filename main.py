from fastapi import FastAPI, HTTPException, status, Depends
from typing import Annotated, List
from models.publics import pokemon_public, pokemon_public_relations, equipo_public, equipo_public_relations, movimiento_public, movimiento_public_relations, naturalezas_public
from models.pokemons import pokemones
from models.pokemon_equipo import pokemon_equipo
from models.ev import ev
from models.equipo import equipo, equipocreate
from models.movimientos import movimientos
from models.naturalezas import naturalezas
from endpoints.ep_teams.post_update_teams import validar_equipo,finalizar_creacion
from sqlmodel import create_engine, Session, select

SQLITE_FILE_PATH = "db_generico.db"

engine = create_engine(f"sqlite:///{SQLITE_FILE_PATH}")

def get_db():
    with Session(engine) as session:
        yield session
SessionDep = Annotated[Session, Depends(get_db)]

app_pokemon = FastAPI()

#ENDPOINTS POKEMONS
@app_pokemon.get("/")
def root():
    return {"Bienvenido a mi pagina!"}

@app_pokemon.get("/pokemons/")
def list(session: SessionDep) -> list[pokemon_public]:
    query = select(pokemones)
    lista_pokemones = session.exec(query)
    return lista_pokemones

@app_pokemon.get("/pokemons/{pokemon_id}")
def show(pokemon_id: int, session: SessionDep) ->pokemon_public_relations:
    pokemon_a_mostrar = session.exec(select(pokemones).where(pokemones.id_pokemon == pokemon_id)).first()
    if pokemon_a_mostrar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Pokémon con ID {pokemon_id} no encontrado")
    return pokemon_a_mostrar

@app_pokemon.get("/pokemons/moves/{id_move}")
def obtener_pokemons_por_movimiento(session: SessionDep,id_move:int) -> List[movimiento_public_relations]:
    nombres_por_move = session.exec(select(movimientos).where(movimientos.id_movimiento == id_move))
    if nombres_por_move is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"ID de movimiento no valida")
    return nombres_por_move

@app_pokemon.delete("/pokemons/{pokemon_id}")
def eliminar_pokemon_por_id(session:SessionDep,pokemon_id: int) -> pokemon_public:
    pokemon_buscado=session.exec(select(pokemones).where(pokemones.id_pokemon==pokemon_id)).first()
    if pokemon_buscado:
        session.delete(pokemon_buscado)
        session.commit
        return pokemon_buscado
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Pokemon de ID {pokemon_id} no existente")

#ENDPOINTS MOVES
@app_pokemon.get("/moves/")
def mostrar_movimientos(session:SessionDep) -> List[movimiento_public]:
    query = select(movimientos)
    movimientos_a_mostrar = session.exec(query)
    return movimientos_a_mostrar

@app_pokemon.get("/moves/{movimiento_id}")
def mostrar_movimiento(session:SessionDep,movimiento_id: int) -> movimiento_public:
    movimiento_a_mostrar = session.exec(select(movimientos).where(movimientos.id_movimiento == movimiento_id)).first()
    if not movimiento_a_mostrar:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'No existe el movimiento con ID {movimiento_id}')
    return movimiento_a_mostrar

#ENDPOINTS TEAMS
@app_pokemon.get("/teams/")
def mostrar_equipos(session: SessionDep) -> List[equipo_public]:
    query = select(equipo)
    lista_equipos = session.exec(query)
    return lista_equipos

@app_pokemon.get("/teams/{equipo_id}")
def mostrar_equipo(equipo_id: int, session:SessionDep) -> equipo_public_relations:
    query= select(equipo).where(equipo.id_equipo==equipo_id)
    equipo_a_mostrar = session.exec(query).first()
    if equipo_a_mostrar is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='No existe el equipo')
    return equipo_a_mostrar

@app_pokemon.post("/teams/", status_code=status.HTTP_201_CREATED)
def create_team(session: SessionDep, equipo_a_crear: equipocreate):
    # Validar el equipo antes de crearlo
    ##if not validar_equipo(equipo_a_crear):
    ##    raise HTTPException(
    ##        status_code=status.HTTP_406_NOT_ACCEPTABLE, 
    ##        detail="Equipo a crear no válido, posible fallo en EVs o lógica que no se alinea con lo ingresado en la generación."
    ##    )
    
    equipo_validado = equipo(
        nombre=equipo_a_crear.nombre,
        generacion=equipo_a_crear.generacion
    )
    
    for pokemon_data in equipo_a_crear.pokemones_a_crear:
        ev_creada = ev(
            hp=pokemon_data.evs.hp,
            attack=pokemon_data.evs.attack,
            defense=pokemon_data.evs.defense,
            special_attack=pokemon_data.evs.special_attack,
            special_defense=pokemon_data.evs.special_defense,
            speed=pokemon_data.evs.speed
        )
        
        session.add(ev_creada)
        session.flush()
        
        pokemon_equipo_a_aniadir = pokemon_equipo(
            id_pokemon_base=pokemon_data.id_pokemon_base,
            id_movimiento_1=pokemon_data.id_movimiento_1,
            id_movimiento_2=pokemon_data.id_movimiento_2,
            id_movimiento_3=pokemon_data.id_movimiento_3,
            id_movimiento_4=pokemon_data.id_movimiento_4,
            id_ev=ev_creada.id_EV,
            id_naturaleza=pokemon_data.id_naturaleza
        )
        equipo_validado.pokemons_equipo.append(pokemon_equipo_a_aniadir)
        session.add(pokemon_equipo_a_aniadir)

    session.add(equipo_validado)
    session.commit()
    session.refresh(equipo_validado)
    
    return equipo_validado

@app_pokemon.put("/teams/{id_equipo}")
def actualizar_equipo(id_equipo: int, equipo_a_actualizar:equipocreate):
    for i,a in enumerate(lista_equipos):
        if a.id_equipo== id_equipo and validar_equipo(equipo_a_actualizar):
            equipo_finalizado=finalizar_creacion(equipo_a_actualizar)
            lista_equipos[i] = equipo_finalizado
            return equipo_a_actualizar
        else:
            raise HTTPException(
                status_code=status.HTTP_406_NOT_ACCEPTABLE, detail='Actualizaciones no validas, posible fallo en EVs o logica que no se alinea a lo ingresado en la generacion'
            )
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail='Equipo no encontrado'
    )

@app_pokemon.delete("/teams/{equipo_id}")
def eliminar_equipos_por_id(session:SessionDep,equipo_id: int) -> equipo_public:
    equipo_buscado=session.exec(select(equipo).where(equipo.id_equipo==equipo_id)).first()
    if not equipo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Equipo de ID {equipo_id} no existente")
    session.delete(equipo_buscado)
    session.commit()
    return equipo_buscado

@app_pokemon.get("/natures/")
def obtener_naturalezas(session:SessionDep) -> List[naturalezas_public]:
    query=select(naturalezas)
    naturalezas_a_mostrar=session.exec(query)
    return naturalezas_a_mostrar
