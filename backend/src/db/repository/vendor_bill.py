from db.schema import VendorBill
from sqlalchemy import select

from .base import BaseRepository


class VendorBillRepository(BaseRepository):
    def get_all(self):
        return self._session.scalars(select(VendorBill)).all()
