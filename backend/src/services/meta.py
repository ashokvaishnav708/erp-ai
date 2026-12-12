from base import BaseService
from db.repository.meta import MetaRepository

class MetaService(BaseService):

    def get_metas(self):
        return MetaRepository(self._session).get_all()
