from sqlalchemy import select

from .base import BaseRepository
from db.schema import PurchaseOrder

class PurchaseOrderRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(PurchaseOrder)).all()