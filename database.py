from typing import Annotated, List
from sqlmodel import create_engine, Session, select
from fastapi import Depends

SQLITE_FILE_PATH = "pokedex.db"

engine = create_engine(f"sqlite:///{SQLITE_FILE_PATH}")

def get_db():
    with Session(engine) as session:
        yield session
SessionDep = Annotated[Session, Depends(get_db)]
