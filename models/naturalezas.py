from sqlmodel import SQLModel, Field

class naturaleza_base(SQLModel):
    nombre: str

class naturalezas(naturaleza_base, table=True):
    id_naturalezas: int = Field(primary_key=True)

class naturalezas_public(naturaleza_base):
    id_naturalezas: int = Field(primary_key=True)