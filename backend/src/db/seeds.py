from db.db import Base, SessionLocal, engine
from db.schema import (
    Material,
    Meta,
    POLine,
    PurchaseOrder,
    Stock,
    Supplier,
    sales_weekly,
)
from erp_source.base import ERPSource
from sqlalchemy import insert


class DatabaseSeeds:
    def __init__(self, source: ERPSource):
        self._source = source

    def execute_seeds(self, reset: bool = False):
        if reset:
            Base.metadata.drop_all(bind=engine)
            Base.metadata.create_all(bind=engine)

        with SessionLocal.begin() as db:
            db.add_all(Meta(**m.model_dump()) for m in self._source.meta())

            suppliers = {
                s.name: Supplier(**s.model_dump()) for s in self._source.suppliers()
            }
            db.add_all(suppliers.values())
            db.flush()

            source_materials = self._source.materials()
            materials = {
                m.sku: Material(
                    sku=m.sku,
                    name=m.name,
                    unit_cost=m.unit_cost,
                    supplier_id=suppliers[m.supplier].id,
                    lead_time_days=m.lead_time_days,
                )
                for m in source_materials
            }
            db.add_all(materials.values())
            db.flush()

            db.add_all(
                Stock(material_id=materials[m.sku].id, on_hand=m.on_hand)
                for m in source_materials
            )

            db.execute(
                insert(sales_weekly),
                [
                    {"material_id": materials[s.sku].id, "week": s.week, "qty": s.qty}
                    for s in self._source.sales_weekly()
                ],
            )

            orders = {
                o.number: PurchaseOrder(
                    **o.model_dump(exclude={"supplier"}),
                    supplier_id=suppliers[o.supplier].id,
                )
                for o in self._source.purchase_orders()
            }
            db.add_all(orders.values())
            db.flush()

            db.add_all(
                POLine(
                    **line.model_dump(exclude={"po_number", "sku"}),
                    po_id=orders[line.po_number].id,
                    material_id=materials[line.sku].id,
                )
                for line in self._source.po_lines()
            )
