from .base import Base, OptionalStr


class Material(Base):
    sku: str
    name: str
    unit_cost: float
    supplier: str
    lead_time_days: int
    on_hand: float
