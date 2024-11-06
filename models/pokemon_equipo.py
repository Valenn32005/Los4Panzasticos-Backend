from sqlmodel import SQLModel, Field, Relationship
from models.movimientos import movimiento_public, movimientos
from models.ev import ev
from models.naturalezas import naturalezas
""" "foreign_key="equipo_integrantes.id_pokemon_equipo" """

class pokemon_equipo_base(SQLModel):
    id_pokemon_equipo: int = Field(primary_key=True)
    id_pokemon_base: int = Field(foreign_key="pokemones.id_pokemon")

class pokemon_equipo(pokemon_equipo_base, table=True):
    id_movimiento_1: int = Field(foreign_key="movimientos.id_movimiento")
    id_movimiento_2: int | None = Field(foreign_key="movimientos.id_movimiento")
    id_movimiento_3: int | None = Field(foreign_key="movimientos.id_movimiento")
    id_movimiento_4: int | None = Field(foreign_key="movimientos.id_movimiento")
    id_ev: int = Field(foreign_key="ev.id_EV")
    id_naturaleza: int = Field(foreign_key="naturalezas.id_naturalezas")

    movimiento_1: movimientos = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_1"})
    movimiento_2: movimientos | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_2"})
    movimiento_3: movimientos | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_3"})
    movimiento_4: movimientos | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemon_equipo.id_movimiento_4"})
    evs: ev = Relationship()
    naturaleza: naturalezas = Relationship()

class pokemon_equipo_public(pokemon_equipo_base):
    movimiento_1: movimiento_public
    movimiento_2: movimiento_public | None
    movimiento_3: movimiento_public | None
    movimiento_4: movimiento_public | None
    evs: ev
    naturaleza: naturalezas
