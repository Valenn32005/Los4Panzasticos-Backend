from database import engine
from sqlmodel import Session, select 
from models.pokemones_mov_lvlup import pokemones_mov_lvlup
from seeds.seed_functions import obtener_movs_lvlup

lista_movimientos_lvlup=obtener_movs_lvlup()

def seed_movimientos_lvlup():
    with Session(engine) as session:
        existe_movimiento_lvlup = session.exec(select(pokemones_mov_lvlup)).first()
        if not existe_movimiento_lvlup:
            for movimiento_a_aniadir in lista_movimientos_lvlup:
                session.add(movimiento_a_aniadir)
            print("Datos de movimientos por lvlup insertados en la base de datos.")
        else:
            print("La tabla de movimientos por lvlup ya contiene datos, omitiendo inserción.")
        session.commit()