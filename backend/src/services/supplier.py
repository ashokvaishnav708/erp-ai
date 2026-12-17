from db.repository.supplier import SupplierRepository

from .base import BaseService


class SupplierService(BaseService):
    def get_suppliers(self):
        return SupplierRepository(self._session).get_all()
