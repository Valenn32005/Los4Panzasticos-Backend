from database import engine
from sqlmodel import Session, select 
from models.habilidades import habilidades
from seeds.seed_functions import obtener_habilidades

lista_habilidades=obtener_habilidades()

def seed_habilidades():
    with Session(engine) as session:
        existe_habilidad = session.exec(select(habilidades)).first()
        if not existe_habilidad:
            for habilidad_a_aniadir in lista_habilidades:
                session.add(habilidad_a_aniadir)
            session.commit()
            print("Datos de habilidades insertados en la base de datos.")
        else:
            print("La tabla de habilidades ya contiene datos, omitiendo inserción.")