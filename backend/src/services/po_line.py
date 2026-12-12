from base import BaseService
from db.repository.po_line import POLineRepository

class POLineService(BaseService):

    def get_po_lines(self):
        return POLineRepository(self._session).get_all()
