from sqlmodel import SQLModel, Field

class pokemones_mov_maquina(SQLModel, table=True):
    id_pokemon: int | None = Field(nullable=False, foreign_key="pokemones.id_pokemon", primary_key=True)
    id_movimiento: int | None = Field(nullable=False, foreign_key="movimientos.id_movimiento", primary_key=True)