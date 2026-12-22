from db.schema import Supplier
from sqlalchemy import select

from .base import BaseRepository


class SupplierRepository(BaseRepository):
    def get_all(self):
        return self._session.scalars(select(Supplier)).all()
