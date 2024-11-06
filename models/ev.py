from sqlmodel import SQLModel, Field

class ev_base(SQLModel):
    hp: int
    attack: int
    defense: int
    special_attack: int
    special_defense: int
    speed: int

class ev(ev_base, table=True):
    id_EV: int = Field(primary_key=True)

class ev_public(ev_base):
    id_EV: int = Field(primary_key=True)