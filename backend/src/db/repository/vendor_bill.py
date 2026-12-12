from sqlalchemy import select

from .base import BaseRepository
from db.schema import VendorBill

class VendorBillRepository(BaseRepository):
    
    def get_all(self):
        return self._session.scalars(select(VendorBill)).all()