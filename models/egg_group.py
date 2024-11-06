from sqlmodel import SQLModel, Field

class egg_base(SQLModel):
    nombre: str

class egg_group(egg_base, table=True):
    id_egg: int = Field(primary_key=True)

class clase_public(egg_base):
    id_egg: int = Field(primary_key=True)