# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.orders import Orders
from app.schemas.orders import OrdersCreate, OrdersUpdate


class CRUDOrders(CRUDBase[Orders, OrdersCreate, OrdersUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Orders]:
        return db.query(Orders).filter(Orders.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Orders]:
        return db.query(Orders).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Orders]:
        return db.query(Orders).filter(getattr(Orders, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Orders:
        obj = db.query(Orders).filter(Orders.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

orders = CRUDOrders(Orders)


# begin #
# ---write your code here--- #
# end #
