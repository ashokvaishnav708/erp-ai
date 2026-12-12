from .base import Base, OptionalStr

class Supplier(Base):
    ref: str # source's own reference for supplier
    name: str
    vat: OptionalStr = None
    iban: OptionalStr = None