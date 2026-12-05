from sqlalchemy import create_engine 
from sqlalchemy.orm import DeclarativeBase,sessionmaker

DATABASE_URL = "sqlite:///./task.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
SessionLocal = sessionmaker(
    blind=engine,
    autoflush=False,
    autocommit=False
)
class Base(DeclarativeBase):
    pass

def get_db():
    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()

