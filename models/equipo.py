from sqlmodel import SQLModel, Field, Relationship
from models.pokemon_equipo import pokemon_equipo, pokemon_equipo_create
from models.equipo_integrantes import equipo_integrantes

class equipo_base(SQLModel):
    nombre: str
    generacion: int

class equipocreate(equipo_base):
    pokemones_a_crear: list[pokemon_equipo_create]

class equipo(equipo_base, table=True):
    id_equipo: int = Field(primary_key=True) 
    pokemons_equipo: list[pokemon_equipo] = Relationship(link_model=equipo_integrantes)
