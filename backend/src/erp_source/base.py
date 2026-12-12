from abc import ABC, abstractmethod

from models import Material, Meta, POLine, PurchaseOrder, SalesWeekly, Supplier


class ERPSource(ABC):
    @abstractmethod
    def meta(self) -> list[Meta]: ...

    @abstractmethod
    def suppliers(self) -> list[Supplier]: ...

    @abstractmethod
    def materials(self) -> list[Material]: ...

    @abstractmethod
    def sales_weekly(self) -> list[SalesWeekly]: ...

    @abstractmethod
    def purchase_orders(self) -> list[PurchaseOrder]: ...

    @abstractmethod
    def po_lines(self) -> list[POLine]: ...
