# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.country import Country
from app.schemas.country import CountryCreate, CountryUpdate


class CRUDCountry(CRUDBase[Country, CountryCreate, CountryUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Country]:
        return db.query(Country).filter(Country.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Country]:
        return db.query(Country).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Country]:
        return db.query(Country).filter(getattr(Country, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Country:
        obj = db.query(Country).filter(Country.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

country = CRUDCountry(Country)


# begin #
# ---write your code here--- #
# end #
