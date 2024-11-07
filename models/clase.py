from sqlmodel import SQLModel, Field, Relationship

class clase_base(SQLModel):
    nombre: str

class clases(clase_base, table=True):
    id_clase: int = Field(primary_key=True)
    
    relacion_clases: list["relacion_tipo"] = Relationship(back_populates="clase")