# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.cartes import Cartes
from app.schemas.cartes import CartesCreate, CartesUpdate


class CRUDCartes(CRUDBase[Cartes, CartesCreate, CartesUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Cartes]:
        return db.query(Cartes).filter(Cartes.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Cartes]:
        return db.query(Cartes).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Cartes]:
        return db.query(Cartes).filter(getattr(Cartes, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Cartes:
        obj = db.query(Cartes).filter(Cartes.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

cartes = CRUDCartes(Cartes)


# begin #
# ---write your code here--- #
# end #
