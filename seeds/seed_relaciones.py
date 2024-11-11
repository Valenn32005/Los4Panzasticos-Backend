from sqlmodel import Session, select
from database import engine  
from models.relacion_tipo import relacion_tipo
from seeds.seed_functions import obtener_relaciones_clases

lista_relaciones = obtener_relaciones_clases()

def seed_relaciones_clases():
    with Session(engine) as session:
        existe_relacion = session.exec(select(relacion_tipo)).first()
        if not existe_relacion:
            for relacion_aniadir in lista_relaciones:
                session.add(relacion_aniadir)
            session.commit()
            print("Datos de huevos ingresados correctamente")
        else:
            print("La base de datos ya contiene datos, omitiendo...")