from pydantic import BaseModel

class pokemons(BaseModel):
    id: int
    nombre: str
    imagen: str
    clase: list[str]

class movimientos(BaseModel):
    id: int
    nombre: str
    tipo: list[str]
    potencia: int
    precision: int
    usos: int
    generacion: str
    categoria: str
    efecto: str

class equipos(BaseModel):
    id: int
    nombre: str
    pokemones: list[int] 
