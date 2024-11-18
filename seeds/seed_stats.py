from sqlmodel import Session, select
from database import engine  
from models.estadisticas import estadisticas
from seeds.seed_functions import obtener_stats

lista_stats = obtener_stats()

def seed_stats():
    with Session(engine) as session:
        existe_stat = session.exec(select(estadisticas)).first()
        if not existe_stat:
            for stat_aniadir in lista_stats:
                session.add(stat_aniadir)
            session.commit()
            print("Datos de estadisticas ingresados correctamente")
        else:
            print("La base de datos ya contiene datos, omitiendo...")