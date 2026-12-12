from fastapi import FastAPI
import uvicorn
from contextlib import asynccontextmanager

from db.db import init_db
from core.logging import setup_logging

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
    return { "status": "ok" }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")