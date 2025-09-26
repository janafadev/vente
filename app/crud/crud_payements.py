# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.payements import Payements
from app.schemas.payements import PayementsCreate, PayementsUpdate


class CRUDPayements(CRUDBase[Payements, PayementsCreate, PayementsUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Payements]:
        return db.query(Payements).filter(Payements.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Payements]:
        return db.query(Payements).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Payements]:
        return db.query(Payements).filter(getattr(Payements, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Payements:
        obj = db.query(Payements).filter(Payements.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

payements = CRUDPayements(Payements)


# begin #
# ---write your code here--- #
# end #
