from db.repository.po_line import POLineRepository

from .base import BaseService


class POLineService(BaseService):
    def get_po_lines(self):
        return POLineRepository(self._session).get_all()
