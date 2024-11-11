from database import engine
from sqlmodel import Session, select 
from models.pokemons import pokemones
from seeds.seed_functions import obtener_pokemons

lista_pokemones=obtener_pokemons()

def seed_pokemones():
    with Session(engine) as session:
        existe_pokemon = session.exec(select(pokemones)).first()
        if not existe_pokemon:
            for pokemon_a_aniadir in lista_pokemones:
                session.add(pokemon_a_aniadir)
            session.commit()
            print("Datos de Pokémon insertados en la base de datos.")
        else:
            print("La tabla pokemones ya contiene datos, omitiendo inserción.")