# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.suppliers import Suppliers
from app.schemas.suppliers import SuppliersCreate, SuppliersUpdate


class CRUDSuppliers(CRUDBase[Suppliers, SuppliersCreate, SuppliersUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Suppliers]:
        return db.query(Suppliers).filter(Suppliers.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Suppliers]:
        return db.query(Suppliers).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Suppliers]:
        return db.query(Suppliers).filter(getattr(Suppliers, field) == value).first()

    def get_by_user_id(self, db: Session, *, user_id: int) -> Optional[Suppliers]:
        """
        Récupère un supplier par son user_id.
        """
        return db.query(Suppliers).filter(Suppliers.user_id == user_id).first()

    def delete(self, db: Session, *, id: int) -> Suppliers:
        obj = db.query(Suppliers).filter(Suppliers.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

suppliers = CRUDSuppliers(Suppliers)


# begin #
# ---write your code here--- #
# end #
