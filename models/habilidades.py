from sqlmodel import SQLModel, Field

class habilidad_base(SQLModel):
    nombre: str

class habilidades(habilidad_base, table=True):
    id_habilidad: int = Field(primary_key=True)

class habilidades_public(habilidad_base):
    id_habilidad: int = Field(primary_key=True)