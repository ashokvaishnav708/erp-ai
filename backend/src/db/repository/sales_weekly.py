from sqlalchemy import Row, select
from sqlalchemy.orm import Session
from collections.abc import Sequence

from db.schema import sales_weekly


class SalesWeeklyRepository:
    """sales_weekly is a Core table, so this returns rows, not model objects."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def get_all(self) -> Sequence[Row]:
        return self.session.execute(select(sales_weekly)).all()
