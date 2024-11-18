from sqlmodel import Session, select
from database import engine  
from models.egg_group import egg_group
from seeds.seed_functions import obtener_egg_group

lista_egg_groups = obtener_egg_group()

def seed_egg_group():
    with Session(engine) as session:
        existe_egg_group = session.exec(select(egg_group)).first()
        if not existe_egg_group:
            for huevo_aniadir in lista_egg_groups:
                session.add(huevo_aniadir)
            session.commit()
            print("Datos de huevos ingresados correctamente")
        else:
            print("La base de datos ya contiene datos, omitiendo...")