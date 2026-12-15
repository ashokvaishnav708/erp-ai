from db.schema import Meta
from sqlalchemy import select

from .base import BaseRepository


class MetaRepository(BaseRepository):
    def get_all(self):
        return self._session.scalars(select(Meta)).all()
