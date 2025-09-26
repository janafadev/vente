# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.order_details import OrderDetails
from app.schemas.order_details import OrderDetailsCreate, OrderDetailsUpdate


class CRUDOrderDetails(CRUDBase[OrderDetails, OrderDetailsCreate, OrderDetailsUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[OrderDetails]:
        return db.query(OrderDetails).filter(OrderDetails.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[OrderDetails]:
        return db.query(OrderDetails).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[OrderDetails]:
        return db.query(OrderDetails).filter(getattr(OrderDetails, field) == value).first()

    def delete(self, db: Session, *, id: int) -> OrderDetails:
        obj = db.query(OrderDetails).filter(OrderDetails.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

order_details = CRUDOrderDetails(OrderDetails)


# begin #
# ---write your code here--- #
# end #
