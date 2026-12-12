from sqlalchemy import Column, Integer, Table, Text, Float
from sqlalchemy.orm import Mapped, mapped_column


from db.db import Base


class Meta(Base):
    __tablename__ = "meta"

    key: Mapped[str] = mapped_column(primary_key=True)
    value: Mapped[str | None]


class Supplier(Base):
    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str | None]
    vat: Mapped[str | None]
    iban: Mapped[str | None]


class Material(Base):
    __tablename__ = "materials"

    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str | None] = mapped_column(unique=True)
    name: Mapped[str | None]
    unit_cost: Mapped[float | None]
    supplier_id: Mapped[int | None]
    lead_time_days: Mapped[int | None]


sales_weekly = Table(
    "sales_weekly",
    Base.metadata,
    Column("material_id", Integer),
    Column("week", Text),
    Column("qty", Float),
)


class Stock(Base):
    __tablename__ = "stock"

    material_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    on_hand: Mapped[float | None]


class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    number: Mapped[str | None] = mapped_column(unique=True)
    supplier_id: Mapped[int | None]
    status: Mapped[str | None]
    ordered_at: Mapped[str | None]
    expected_at: Mapped[str | None]
    received_at: Mapped[str | None]
    note: Mapped[str | None]


class POLine(Base):
    __tablename__ = "po_lines"

    id: Mapped[int] = mapped_column(primary_key=True)
    po_id: Mapped[int | None]
    material_id: Mapped[int | None]
    qty: Mapped[float | None]
    qty_received: Mapped[float | None]
    qty_invoiced: Mapped[float | None]
    unit_price: Mapped[float | None]


class VendorBill(Base):
    __tablename__ = "vendor_bills"

    id: Mapped[int] = mapped_column(primary_key=True)
    reference: Mapped[str | None]
    supplier_id: Mapped[int | None]
    po_id: Mapped[int | None]
    total: Mapped[float | None]
    payload: Mapped[str | None]
    status: Mapped[str | None]
    created_at: Mapped[str | None]
