from database import engine
from sqlmodel import Session, select 
from models.pokemones_mov_maquina import pokemones_mov_maquina
from seeds.seed_functions import obtener_movs_maquina

lista_movimientos_maquina=obtener_movs_maquina()

def seed_movimientos_maquina():
    with Session(engine) as session:
        existe_movimiento_maquina = session.exec(select(pokemones_mov_maquina)).first()
        if not existe_movimiento_maquina:
            for movimiento_a_aniadir in lista_movimientos_maquina:
                session.add(movimiento_a_aniadir)
            print("Datos de movimientos por maquina insertados en la base de datos.")
        else:
            print("La tabla de movimientos por maquina ya contiene datos, omitiendo inserción.")
        session.commit()