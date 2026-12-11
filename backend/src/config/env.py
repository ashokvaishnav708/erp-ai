import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]

DB_PATH = Path(os.getenv("DATA_DIR", ROOT_DIR / "data")) / "erp.db"