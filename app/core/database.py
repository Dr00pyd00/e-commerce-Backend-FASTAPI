from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session

from app.core.my_settings import my_settings



engine = create_engine(url=my_settings.DATABASE_URL_POSTGRESQL)


class Base(DeclarativeBase):
    pass


session_local = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


#==== Dependence for get the database ====#
def get_db() -> Generator[Session, None, None]:
    db = session_local()
    try:
        yield db
    finally:
        db.close()  
