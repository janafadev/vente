# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.images import Images
from app.schemas.images import ImagesCreate, ImagesUpdate


class CRUDImages(CRUDBase[Images, ImagesCreate, ImagesUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Images]:
        return db.query(images).filter(images.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Images]:
        return db.query(images).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Images]:
        return db.query(images).filter(getattr(images, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Images:
        obj = db.query(images).filter(images.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

images = CRUDImages(Images)


# begin #
# ---write your code here--- #
# end #
