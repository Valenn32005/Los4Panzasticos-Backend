from fastapi import FastAPI, HTTPException, status
from typing import List
from sqlmodel import select, delete
import sys
sys.path.append("/home/usuario/tp2/tp2_parte2/LosCuatroPanzasticos")
from database import SessionDep
from models.publics import pokemon_public, pokemon_public_relations, equipo_public, equipo_public_relations, movimiento_public, movimiento_public_relations, naturalezas_public
from models.equipo import equipocreate, equipo
from models.equipo_integrantes import equipo_integrantes
from models.movimientos import movimientos
from models.pokemons import pokemones
from models.ev import ev
from models.pokemon_equipo import pokemon_equipo
from models.naturalezas import naturalezas
from endpoints.ep_teams.post_update_teams import validar_generacion, validar_cant_pokemones, validar_movimientos, validar_suma_evs, validar_pokemons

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
def obtener_pokemons_por_movimiento(session: SessionDep, id_move: int) -> List[movimiento_public_relations]:
    nombres_por_move = session.exec(select(movimientos).where(movimientos.id_movimiento == id_move)).all()
    if not nombres_por_move:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID de movimiento no válida")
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
def mostrar_movimiento(session:SessionDep,movimiento_id: int) -> movimiento_public_relations:
    movimiento_a_mostrar = session.exec(select(movimientos).where(movimientos.id_movimiento == movimiento_id)).first()
    if not movimiento_a_mostrar:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'No existe el movimiento con ID{movimiento_id}')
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
    if not validar_pokemons(equipo_a_crear, session):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Id de pokemones ingresadas no validas")
    if not validar_generacion(equipo_a_crear):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Fallo en la logica de la generacion del equipo.")
    elif not validar_cant_pokemones(equipo_a_crear):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Cantidad de pokemones invalida.")
    elif not validar_suma_evs(equipo_a_crear):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Suma de EVS mayor a 510.")
    elif not validar_movimientos(equipo_a_crear,session):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Movimientos asignados no validos.")
    equipo_validado = equipo(
        nombre=equipo_a_crear.nombre,
        generacion=equipo_a_crear.generacion
    )
    for info_pokemon in equipo_a_crear.pokemones_a_crear:
        ev_creada = ev(
            hp=info_pokemon.evs.hp,
            attack=info_pokemon.evs.attack,
            defense=info_pokemon.evs.defense,
            special_attack=info_pokemon.evs.special_attack,
            special_defense=info_pokemon.evs.special_defense,
            speed=info_pokemon.evs.speed
        )
        session.add(ev_creada)
        session.flush()
        
        pokemon_equipo_a_aniadir = pokemon_equipo(
            id_pokemon_base=info_pokemon.id_pokemon_base,
            id_movimiento_1=info_pokemon.id_movimiento_1,
            id_movimiento_2=info_pokemon.id_movimiento_2,
            id_movimiento_3=info_pokemon.id_movimiento_3,
            id_movimiento_4=info_pokemon.id_movimiento_4,
            id_ev=ev_creada.id_EV,
            id_naturaleza=info_pokemon.id_naturaleza
        )
        equipo_validado.pokemons_equipo.append(pokemon_equipo_a_aniadir)
        session.add(pokemon_equipo_a_aniadir)
    session.add(equipo_validado)
    session.commit()
    session.refresh(equipo_validado)
    return equipo_validado

@app_pokemon.put("/teams/{equipo_id}")
def update_team(equipo_id: int, equipo_a_crear: equipocreate, session: SessionDep):
    equipo_existente = session.exec(select(equipo).where(equipo.id_equipo == equipo_id)).first()
    if not equipo_existente:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
    if not validar_pokemons(equipo_a_crear,session):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Id de pokemones ingresadas no validas")
    if not validar_generacion(equipo_a_crear):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Fallo en la logica de la generacion del equipo.")
    elif not validar_cant_pokemones(equipo_a_crear):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Cantidad de pokemones invalida.")
    elif not validar_suma_evs(equipo_a_crear):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Suma de EVS mayor a 510.")
    elif not validar_movimientos(equipo_a_crear,session):
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Movimientos asignados no validos.")
    equipo_existente.nombre = equipo_a_crear.nombre
    equipo_existente.generacion = equipo_a_crear.generacion
    query=select(pokemon_equipo).join(equipo_integrantes, equipo_integrantes.id_pokemon_equipo == pokemon_equipo.id_pokemon_base).where(equipo_integrantes.id_equipo == equipo_id)
    pokemones_existentes = session.exec(query).all()
    pokemones_existentes_dict = {pokemon.id_pokemon_base: pokemon for pokemon in pokemones_existentes}
    ids_pokemones_a_crear = {pokemon_data.id_pokemon_base for pokemon_data in equipo_a_crear.pokemones_a_crear}
    for id_pokemon, pokemon_existente in pokemones_existentes_dict.items():
        if id_pokemon not in ids_pokemones_a_crear:
            session.exec(delete(equipo_integrantes).where(equipo_integrantes.id_equipo == equipo_id,equipo_integrantes.id_pokemon_equipo == id_pokemon))
            if session.exec(select(equipo_integrantes).where(equipo_integrantes.id_pokemon_equipo == id_pokemon)).first() is None:
                session.delete(pokemon_existente)
                ev_a_eliminar = session.exec(select(ev).where(ev.id_EV == pokemon_existente.evs.id_EV)).first()
                if ev_a_eliminar:
                    session.delete(ev_a_eliminar)

    for info_pokemon in equipo_a_crear.pokemones_a_crear:
        if info_pokemon.id_pokemon_base in pokemones_existentes_dict:
            pokemon_existente = pokemones_existentes_dict[info_pokemon.id_pokemon_base]
            pokemon_existente.id_naturaleza = info_pokemon.id_naturaleza
            pokemon_existente.id_movimiento_1 = info_pokemon.id_movimiento_1
            pokemon_existente.id_movimiento_2 = info_pokemon.id_movimiento_2
            pokemon_existente.id_movimiento_3 = info_pokemon.id_movimiento_3
            pokemon_existente.id_movimiento_4 = info_pokemon.id_movimiento_4
            if pokemon_existente.evs:
                pokemon_existente.evs.hp = info_pokemon.evs.hp
                pokemon_existente.evs.attack = info_pokemon.evs.attack
                pokemon_existente.evs.defense = info_pokemon.evs.defense
                pokemon_existente.evs.special_attack = info_pokemon.evs.special_attack
                pokemon_existente.evs.special_defense = info_pokemon.evs.special_defense
                pokemon_existente.evs.speed = info_pokemon.evs.speed
            else:
                nueva_ev = ev(
                    hp=info_pokemon.evs.hp,
                    attack=info_pokemon.evs.attack,
                    defense=info_pokemon.evs.defense,
                    special_attack=info_pokemon.evs.special_attack,
                    special_defense=info_pokemon.evs.special_defense,
                    speed=info_pokemon.evs.speed
                )
                session.add(nueva_ev)
                session.flush()
                pokemon_existente.evs = nueva_ev
        else:
            nueva_ev = ev(
                hp=info_pokemon.evs.hp,
                attack=info_pokemon.evs.attack,
                defense=info_pokemon.evs.defense,
                special_attack=info_pokemon.evs.special_attack,
                special_defense=info_pokemon.evs.special_defense,
                speed=info_pokemon.evs.speed
            )
            session.add(nueva_ev)
            session.flush()  
            nuevo_pokemon = pokemon_equipo(
                id_pokemon_base=info_pokemon.id_pokemon_base,
                evs=nueva_ev,
                id_naturaleza=info_pokemon.id_naturaleza,
                id_movimiento_1=info_pokemon.id_movimiento_1,
                id_movimiento_2=info_pokemon.id_movimiento_2,
                id_movimiento_3=info_pokemon.id_movimiento_3,
                id_movimiento_4=info_pokemon.id_movimiento_4
            )
            session.add(nuevo_pokemon)
            session.flush()  
            nueva_relacion = equipo_integrantes(id_equipo=equipo_id,id_pokemon_equipo=nuevo_pokemon.id_pokemon_base)
            session.add(nueva_relacion)

    session.commit()
    session.refresh(equipo_existente)  
    return equipo_existente

@app_pokemon.delete("/teams/{equipo_id}")
def eliminar_equipos_por_id(session:SessionDep,equipo_id: int) -> equipo_public:
    equipo_buscado=session.exec(select(equipo).where(equipo.id_equipo==equipo_id)).first()
    if not equipo_buscado:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Equipo de ID {equipo_id} no existente")
    session.delete(equipo_buscado)
    session.commit()
    return equipo_buscado

@app_pokemon.get("/natures/")
def obtener_naturalezas(session:SessionDep) -> List[naturalezas_public]:
    query=select(naturalezas)
    naturalezas_a_mostrar=session.exec(query)
    return naturalezas_a_mostrar
