import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

from pydantic_settings import BaseSettings


class Config(BaseSettings):
    app_name: str = "erp-backend"
    debug: bool = False
    db_name: str = "erp.db"
    seeds_dir_name: str = "erp_csvs"

    @property
    def db_url(self):
        return f"sqlite:///{ROOT_DIR}/data/{self.db_name}"

    @property
    def seeds_path(self):
        return ROOT_DIR / self.seeds_dir_name


config = Config()
