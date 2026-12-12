from base import BaseService
from db.repository.stock import StockRepository


class StockService(BaseService):
    def get_stocks(self):
        return StockRepository(self._session).get_all()
