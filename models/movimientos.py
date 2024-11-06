from sqlmodel import SQLModel, Field

class movimiento_base(SQLModel):
    nombre: str
    tipo: str
    potencia: int | None
    precision: int | None
    usos: int | None
    generacion: int
    categoria: str
    effect: str


class movimientos(movimiento_base, table=True):
    id_movimiento: int = Field(primary_key=True)

class movimiento_public(movimiento_base):
    id_movimiento: int = Field(primary_key=True)