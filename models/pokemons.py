from sqlmodel import SQLModel, Field, Relationship
from models.pokemones_mov_huevo import pokemones_mov_huevo
from models.pokemones_mov_lvlup import pokemones_mov_lvlup
from models.pokemones_mov_maquina import pokemones_mov_maquina
from models.estadisticas import estadisticas
from models.clase import clases
from models.movimientos import movimientos
from models.egg_group import egg_group 
from models.habilidades import habilidades
from models.relacion_tipo import relacion_tipo

class pokemon_base(SQLModel):
    nombre: str
    altura: int
    peso: int
    imagen: str | None


class pokemones(pokemon_base, table=True):
    id_pokemon: int = Field(primary_key=True)
    id_egg_group_1: int | None = Field(default= None, foreign_key="egg_group.id_egg") 
    id_egg_group_2: int | None = Field(default= None, foreign_key="egg_group.id_egg") 
    id_habilidad_1: int | None = Field(default= None, foreign_key="habilidades.id_habilidad")
    id_habilidad_2: int | None = Field(default= None, foreign_key="habilidades.id_habilidad")
    id_clase_1: int | None = Field(default= None, foreign_key="clases.id_clase")
    id_clase_2: int | None = Field(default= None, foreign_key="clases.id_clase")
    id_estadisticas: int | None = Field(default= None, foreign_key="estadisticas.id_stats")

    egg_group_1: egg_group | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemones.id_egg_group_1"})
    egg_group_2: egg_group | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemones.id_egg_group_2"})
    habilidad_1: habilidades | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemones.id_habilidad_1"})
    habilidad_2: habilidades | None = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemones.id_habilidad_2"})
    clase_1: clases = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemones.id_clase_1"})
    clase_2: clases = Relationship(sa_relationship_kwargs={"foreign_keys": "pokemones.id_clase_2"})    
    stats: estadisticas = Relationship()
    mov_tipo_huevo: list["movimientos"] = Relationship(back_populates="pokemones_por_egg", link_model=pokemones_mov_huevo)
    mov_tipo_lvlup: list["movimientos"] = Relationship(back_populates="pokemones_por_lvlup", link_model=pokemones_mov_lvlup)
    mov_tipo_maquina: list["movimientos"] = Relationship(back_populates="pokemones_por_maquina", link_model=pokemones_mov_maquina)