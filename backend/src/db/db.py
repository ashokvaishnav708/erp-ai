from sqlalchemy import create_engine, Text, Float
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from core.config import config, ROOT_DIR

(ROOT_DIR / "data").mkdir(exist_ok=True)
engine = create_engine(config.db_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False)

class Base(DeclarativeBase):
    type_annotation_map = {str: Text, float: Float}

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