from .base import Base


class POLine(Base):
    po_number: str
    sku: str
    qty: float
    qty_received: float
    qty_invoiced: float
    unit_price: float
