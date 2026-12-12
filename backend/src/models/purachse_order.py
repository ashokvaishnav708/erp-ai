from .base import Base, OptionalStr

class PurchaseOrder(Base):
    number: str
    supplier_ref: str
    status: str
    ordered_at: str
    expected_at: OptionalStr
    received_at: OptionalStr
    note: OptionalStr