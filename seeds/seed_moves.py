from database import engine
from sqlmodel import Session, select 
from models.movimientos import movimientos
from seeds.seed_functions import obtener_movimientos, obtener_movs_huevo, obtener_movs_lvlup, obtener_movs_maquina

lista_movimientos=obtener_movimientos()
lista_movimientos_huevo=obtener_movs_huevo()
lista_movimientos_lvlup=obtener_movs_lvlup()
lista_movimientos_maquina=obtener_movs_maquina()

def seed_movimientos():
    with Session(engine) as session:
        existe_movimiento = session.exec(select(movimientos)).first()
        if not existe_movimiento:
            for movimiento_a_aniadir in lista_movimientos:
                session.add(movimiento_a_aniadir)
            print("Datos de movimientos insertados en la base de datos.")
        else:
            print("La tabla de movimientos ya contiene datos, omitiendo inserción.")
        session.commit()