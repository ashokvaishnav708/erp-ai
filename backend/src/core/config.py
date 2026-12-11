import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

from pydantic_settings import BaseSettings

class Config(BaseSettings):
    app_name: str = "erp-backend"
    debug: bool = False
    db_name: str = "erp.db"

    @property
    def db_url(self):
        return f"sqlite:///{ROOT_DIR}/data/{self.db_name}"

config = Config()