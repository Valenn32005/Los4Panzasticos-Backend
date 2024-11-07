from sqlmodel import SQLModel, Field, Relationship

class equipo_integrantes(SQLModel,table=True):
    id_equipo: int = Field(foreign_key="equipo.id_equipo",primary_key=True)
    id_pokemon_equipo: int = Field(foreign_key="pokemon_equipo.id_pokemon_equipo")

