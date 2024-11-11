from database import engine
from sqlmodel import Session, select 
from models.pokemones_mov_huevo import pokemones_mov_huevo
from seeds.seed_functions import obtener_movs_huevo

lista_movimientos_huevo=obtener_movs_huevo()

def seed_movimientos_huevo():
    with Session(engine) as session:
        existe_movimiento_huevo = session.exec(select(pokemones_mov_huevo)).first()
        if not existe_movimiento_huevo:
            for movimiento_a_aniadir in lista_movimientos_huevo:
                session.add(movimiento_a_aniadir)
            print("Datos de movimientos por huevo insertados en la base de datos.")
        else:
            print("La tabla de movimientos por huevo ya contiene datos, omitiendo inserción.")
        session.commit()