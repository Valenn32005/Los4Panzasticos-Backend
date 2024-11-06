from sqlmodel import SQLModel, Field

class clase_base(SQLModel):
    nombre: str

class clases(clase_base, table=True):
    id_clase: int = Field(primary_key=True)

class clase_public(clase_base):
    id_clase: int
