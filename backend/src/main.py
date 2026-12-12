from contextlib import asynccontextmanager

import uvicorn
from core.config import config
from core.logging import setup_logging
from db.db import get_db, init_db
from db.seeds import DatabaseSeeds
from erp_source.csv import CSVSource
from fastapi import Depends, FastAPI
from services.material import MaterialService
from sqlalchemy.orm import Session

setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="ERP-AI", lifespan=lifespan)


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/load_data")
def load_data():
    csv_source = CSVSource(config.seeds_path)
    DatabaseSeeds(csv_source).execute_seeds()
    print("Seeds executed.")
    return {"status": "ok"}


@app.get("/api/get_materials")
def get_materials(session: Session = Depends(get_db)):
    material_service = MaterialService(session=session)
    materials = material_service.get_materials()
    return {"status": "ok", "materials": len(materials)}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
