from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.config import DB_PATH

engine = create_engine(DB_PATH)
SessionLocal = sessionmaker(bind=engine, autoflush=False)

Base = declarative_base()

def create_tables():
    Base.metadata.create_all(bind=engine)

def init_db():
    create_tables()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

