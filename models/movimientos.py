from sqlmodel import SQLModel, Field, Relationship
from models.pokemones_mov_maquina import pokemones_mov_maquina
from models.pokemones_mov_huevo import pokemones_mov_huevo
from models.pokemones_mov_lvlup import pokemones_mov_lvlup

class movimiento_base(SQLModel):
    nombre: str | None
    tipo: str | None 
    potencia: int | None
    precision: int | None
    usos: int | None
    generacion: str | None
    categoria: str | None
    effect: str | None


class movimientos(movimiento_base, table=True):
    id_movimiento: int = Field(primary_key=True)
    pokemones_por_egg: list["pokemones"] = Relationship(back_populates="mov_tipo_huevo", link_model=pokemones_mov_huevo)
    pokemones_por_lvlup: list["pokemones"] = Relationship(back_populates="mov_tipo_lvlup", link_model=pokemones_mov_lvlup)
    pokemones_por_maquina: list["pokemones"] = Relationship(back_populates="mov_tipo_maquina", link_model=pokemones_mov_maquina)
