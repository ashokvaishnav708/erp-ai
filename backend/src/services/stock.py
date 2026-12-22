from db.repository.stock import StockRepository

from .base import BaseService


class StockService(BaseService):
    def get_stocks(self):
        return StockRepository(self._session).get_all()
