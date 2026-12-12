from base import BaseService
from db.repository.supplier import SupplierRepository

class SupplierService(BaseService):

    def get_suppliers(self):
        return SupplierRepository(self._session).get_all()
