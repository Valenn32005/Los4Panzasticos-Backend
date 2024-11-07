from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from models.pokemons import pokemones
from models.movimientos import movimientos
from models.ev import ev, evcreate
from models.naturalezas import naturalezas
""" "foreign_key="equipo_integrantes.id_pokemon_equipo" """

class pokemon_equipo_base(SQLModel):
    id_pokemon_base: int = Field(foreign_key="pokemones.id_pokemon")

class pokemon_equipo_create(pokemon_equipo_base):
    evs: evcreate
    id_naturaleza: int
    id_movimiento_1: int
    id_movimiento_2: Optional[int] = None
    id_movimiento_3: Optional[int] = None  # Ahora es opcional
    id_movimiento_4: Optional[int] = None  # Ahora es opcional

class pokemon_equipo(pokemon_equipo_base, table=True):
    id_pokemon_equipo: int = Field(primary_key=True)
    id_movimiento_1: int = Field(foreign_key="movimientos.id_movimiento")
    id_movimiento_2: int | None = Field(foreign_key="movimientos.id_movimiento")
    id_movimiento_3: int | None = Field(foreign_key="movimientos.id_movimiento")
    id_movimiento_4: int | None = Field(foreign_key="movimientos.id_movimiento")
    id_ev: int = Field(foreign_key="ev.id_EV")
    id_naturaleza: int = Field(foreign_key="naturalezas.id_naturalezas")
    
    
    pokemon_base: pokemones = Relationship()
    movimiento_1: movimientos = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_1"})
    movimiento_2: movimientos | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_2"})
    movimiento_3: movimientos | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_3"})
    movimiento_4: movimientos | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_4"})
    evs: ev = Relationship()
    naturaleza: naturalezas = Relationship()
