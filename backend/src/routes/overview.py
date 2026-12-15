from db.db import get_db
from fastapi import APIRouter, Depends
from services import (
    MaterialService,
    MetaService,
    POLineService,
    PurchaseOrderService,
    SupplierService,
)
from sqlalchemy.orm import Session

overview_router = APIRouter()


@overview_router.get("/api/overview")
async def get_overview(session: Session = Depends(get_db)):
    purchase_orders = PurchaseOrderService(session=session).get_purchase_orders()
    materials = MaterialService(session=session).get_materials()
    suppliers = SupplierService(session=session).get_suppliers()
    po_lines = POLineService(session=session).get_po_lines()
    meta = MetaService(session=session).get_meta()[0]

    return {
        "status": "ok",
        "data": {
            "purchase_orders": purchase_orders,
            "materials": materials,
            "suppliers": suppliers,
            "po_lines": po_lines,
            "latest": meta.value,
        },
    }
