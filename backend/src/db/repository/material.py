from sqlalchemy import select

from backend.src.db.repository.base import BaseRepository
from db.schema import Material

class MaterialRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(Material)).all()