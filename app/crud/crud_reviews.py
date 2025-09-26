# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.reviews import Reviews
from app.schemas.reviews import ReviewsCreate, ReviewsUpdate


class CRUDReviews(CRUDBase[Reviews, ReviewsCreate, ReviewsUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Reviews]:
        return db.query(Reviews).filter(Reviews.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Reviews]:
        return db.query(Reviews).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Reviews]:
        return db.query(Reviews).filter(getattr(Reviews, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Reviews:
        obj = db.query(Reviews).filter(Reviews.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

reviews = CRUDReviews(Reviews)


# begin #
# ---write your code here--- #
# end #
