from sqlmodel import SQLModel, Field

class estadisticas(SQLModel,table=True):
    id_stats: int | None = Field(nullable=False, primary_key=True)
    hp: int
    attack: int
    defense: int
    special_attack: int
    special_defense: int
    speed: int
