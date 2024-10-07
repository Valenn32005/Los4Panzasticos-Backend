from fastapi import FastAPI, HTTPException, status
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

class info_pokemon(BaseModel):
    id: int
    imagen: str
    altura: int
    peso: int
    habilidades: list[str]
    movimientos_por_levelup : list[str]
    movimientos_por_evolucionar: list[str]
    movimientos_por_tm: list[str]
    movimientos_por_huevo: list[str]
    
app_pokemon = FastAPI()

@app_pokemon.get("/")
def root():
    return {"Bienvenido a mi pagina!"}
