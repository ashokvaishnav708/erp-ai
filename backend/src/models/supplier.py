from .base import Base, OptionalStr


class Supplier(Base):
    name: str
    vat: OptionalStr = None
    iban: OptionalStr = None
