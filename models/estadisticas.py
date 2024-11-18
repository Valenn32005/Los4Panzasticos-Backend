from sqlmodel import SQLModel, Field

class estadistica_base(SQLModel):
    hp: int
    attack: int
    defense: int
    special_attack: int
    special_defense: int
    speed: int

class estadisticas(estadistica_base,table=True):
    id_stats: int | None = Field(nullable=False, primary_key=True)

