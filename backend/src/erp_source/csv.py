import csv
from pathlib import Path

from models import Material, Meta, POLine, PurchaseOrder, SalesWeekly, Supplier

from .base import ERPSource


class CSVSource(ERPSource):
    def __init__(self, directory: Path):
        super().__init__()
        self._directory = directory

    def _rows(self, name: str) -> list[dict[str, str]]:
        path = self._directory / name
        if not path.exists():
            raise FileNotFoundError(f"Missing {path}.")

        with open(path, newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    def meta(self):
        return [Meta(**row) for row in self._rows("meta.csv")]

    def suppliers(self):
        return [Supplier(**row) for row in self._rows("suppliers.csv")]

    def materials(self):
        return [Material(**row) for row in self._rows("materials.csv")]

    def sales_weekly(self):
        return [SalesWeekly(**row) for row in self._rows("sales_weekly.csv")]

    def purchase_orders(self):
        return [PurchaseOrder(**row) for row in self._rows("purchase_orders.csv")]

    def po_lines(self):
        return [POLine(**row) for row in self._rows("po_lines.csv")]
