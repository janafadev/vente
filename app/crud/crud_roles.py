# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.roles import Roles
from app.schemas.roles import RolesCreate, RolesUpdate


class CRUDRoles(CRUDBase[Roles, RolesCreate, RolesUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Roles]:
        return db.query(Roles).filter(Roles.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Roles]:
        return db.query(Roles).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Roles]:
        return db.query(Roles).filter(getattr(Roles, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Roles:
        obj = db.query(Roles).filter(Roles.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

roles = CRUDRoles(Roles)


# begin #
# ---write your code here--- #
# end #
