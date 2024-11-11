from database import engine
from sqlmodel import Session, select 
from models.naturalezas import naturalezas
from seeds.seed_functions import obtener_naturalezas

lista_naturalezas=obtener_naturalezas()

def seed_naturalezas():
    with Session(engine) as session:
        existe_naturaleza = session.exec(select(naturalezas)).first()
        if not existe_naturaleza:
            for naturaleza_a_aniadir in lista_naturalezas:
                session.add(naturaleza_a_aniadir)
            session.commit()
            print("Datos de naturalezas insertados en la base de datos.")
        else:
            print("La tabla naturalezas ya contiene datos, omitiendo inserción.")