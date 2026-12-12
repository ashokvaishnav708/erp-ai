from sqlalchemy import select

from .base import BaseRepository
from db.schema import Supplier

class SupplierRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(Supplier)).all()