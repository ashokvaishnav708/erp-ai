from core.config import ROOT_DIR, config
from sqlalchemy import Float, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

engine = create_engine(config.db_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    type_annotation_map = {str: Text, float: Float}  # noqa: RUF012


def create_tables():
    Base.metadata.create_all(bind=engine)


def init_db():
    (ROOT_DIR / "data").mkdir(exist_ok=True)
    create_tables()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
