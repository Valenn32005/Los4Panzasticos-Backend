from sqlmodel import SQLModel, Field, Relationship
from typing import List

class RelacionTipoBase(SQLModel):
    damage_factor: int

class relacion_tipo(RelacionTipoBase, table=True):
    id_relacion: int = Field(nullable=False,primary_key=True)
    id_clase_a_comparar: int = Field(nullable=False, foreign_key="clases.id_clase", primary_key=True)
    
class clase_base(SQLModel):
    nombre: str

class clases(clase_base, table=True):
    id_clase: int = Field(primary_key=True)
    relaciones: list[relacion_tipo] = Relationship()