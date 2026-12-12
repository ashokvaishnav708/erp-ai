from .base import Base


class SalesWeekly(Base):
    sku: str
    week: str
    qty: float
