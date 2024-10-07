from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app_pokemon = FastAPI()

@app_pokemon.get("/")
def root():
    return {"Bienvenido a mi pagina!"}