from db.repository.vendor_bill import VendorBillRepository

from .base import BaseService


class VendorBillService(BaseService):
    def get_vendor_bills(self):
        return VendorBillRepository(self._session).get_all()
