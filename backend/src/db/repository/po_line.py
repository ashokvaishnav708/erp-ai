from sqlalchemy import select

from backend.src.db.repository.base import BaseRepository
from db.schema import POLine

class POLineRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(POLine)).all()