from db.repository.sales_weekly import SalesWeeklyRepository

from .base import BaseService


class SalesWeeklyService(BaseService):
    def get_weekly_sales(self):
        return SalesWeeklyRepository(self._session).get_all()
