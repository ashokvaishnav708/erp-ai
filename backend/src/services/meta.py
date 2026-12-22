from db.repository.meta import MetaRepository

from .base import BaseService


class MetaService(BaseService):
    def get_meta(self):
        return MetaRepository(self._session).get_all()
