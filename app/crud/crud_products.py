# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.products import Products
from app.schemas.products import ProductsCreate, ProductsUpdate


class CRUDProducts(CRUDBase[Products, ProductsCreate, ProductsUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Products]:
        return db.query(Products).filter(Products.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Products]:
        return db.query(Products).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Products]:
        return db.query(Products).filter(getattr(Products, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Products:
        obj = db.query(Products).filter(Products.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

products = CRUDProducts(Products)


# begin #
# ---write your code here--- #
# end #
