from sqlmodel import SQLModel, Field

class RelacionTipoBase(SQLModel):
    fortaleza: float
    debilidad: float

class relacion_tipo(RelacionTipoBase, table=True):
    id_relacion: int | None = Field(nullable=False, foreign_key="clases.id_clase", primary_key=True)
