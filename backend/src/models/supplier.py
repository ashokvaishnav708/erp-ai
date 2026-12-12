from .base import BaseRecord, OptionalStr

class Supplier(BaseRecord):
    ref: str # source's own reference for supplier
    name: str
    vat: OptionalStr = None
    iban: OptionalStr = None