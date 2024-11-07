from sqlmodel import SQLModel, Field

class ev_base(SQLModel):
    hp: int
    attack: int
    defense: int
    special_attack: int
    special_defense: int
    speed: int

class evcreate(ev_base):
    pass

class ev(ev_base, table=True):
    id_EV: int = Field(primary_key=True)