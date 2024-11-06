from sqlmodel import SQLModel, Field, Relationship
from models.pokemon_equipo import pokemon_equipo_public, pokemon_equipo

class equipo_integrantes(SQLModel,table=True):
    id_equipo: int = Field(foreign_key="equipo.id_equipo",primary_key=True)
    id_pokemon_equipo: int = Field(foreign_key="pokemon_equipo.id_pokemon_equipo")

class equipo_base(SQLModel):
    nombre: str
    generacion: int

class equipo(equipo_base, table=True):
    id_equipo: int = Field(primary_key=True) 
    pokemons_equipo: list[pokemon_equipo] = Relationship(link_model=equipo_integrantes)

class equipo_public(equipo_base):
    id_equipo: int = Field(primary_key=True)
    pokemons_equipo: list[pokemon_equipo_public]