from sqlalchemy import select

from backend.src.db.repository.base import BaseRepository
from db.schema import Supplier

class SupplierRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(Supplier)).all()