from sqlalchemy import select

from backend.src.db.repository.base import BaseRepository
from db.schema import Meta

class MetaRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(Meta)).all()