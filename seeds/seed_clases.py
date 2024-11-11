from sqlmodel import Session, select
from database import engine  
from models.clase import clases
from seeds.seed_functions import obtener_clases

lista_clases = obtener_clases()

def seed_clases():
    with Session(engine) as session:
        existe_clase = session.exec(select(clases)).first()
        if not existe_clase:
            for clase_aniadir in lista_clases:
                session.add(clase_aniadir)
            session.commit()
            print("Datos de clases ingresados correctamente")
        else:
            print("La base de datos ya contiene datos, omitiendo...")