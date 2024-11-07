from sqlmodel import SQLModel, Field, Relationship
from models.clase import clases

class RelacionTipoBase(SQLModel):
    damage_factor: int

class relacion_tipo(RelacionTipoBase, table=True):
    id_relacion: int = Field(nullable=False, foreign_key="clases.id_clase", primary_key=True)
    id_clase_a_comparar: int = Field(nullable=False, primary_key=True)

    clase: clases = Relationship(back_populates="relacion_clases")