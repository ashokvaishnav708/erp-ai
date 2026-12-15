from db.schema import Material
from sqlalchemy import select

from .base import BaseRepository


class MaterialRepository(BaseRepository):
    def get_all(self):
        return self._session.scalars(select(Material)).all()
