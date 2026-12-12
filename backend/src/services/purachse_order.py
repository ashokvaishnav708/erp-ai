from base import BaseService
from db.repository.purachse_order import PurchaseOrderRepository


class PurchaseOrderService(BaseService):
    def get_purchase_orders(self):
        return PurchaseOrderRepository(self._session).get_all()
