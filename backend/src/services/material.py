from db.repository.material import MaterialRepository

from .base import BaseService


class MaterialService(BaseService):
    def get_materials(self):
        return MaterialRepository(self._session).get_all()
