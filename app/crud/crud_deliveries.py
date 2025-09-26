# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.deliveries import Deliveries
from app.schemas.deliveries import DeliveriesCreate, DeliveriesUpdate


class CRUDDeliveries(CRUDBase[Deliveries, DeliveriesCreate, DeliveriesUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Deliveries]:
        return db.query(Deliveries).filter(Deliveries.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Deliveries]:
        return db.query(Deliveries).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Deliveries]:
        return db.query(Deliveries).filter(getattr(Deliveries, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Deliveries:
        obj = db.query(Deliveries).filter(Deliveries.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

deliveries = CRUDDeliveries(Deliveries)


# begin #
# ---write your code here--- #
# end #
