from sqlalchemy import select

from .base import BaseRepository
from db.schema import Meta

class MetaRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(Meta)).all()