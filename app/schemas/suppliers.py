# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .users import Users


class SuppliersBase(BaseModel):
    contact_name: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    user_id: Optional[int] = None


class SuppliersCreate(SuppliersBase):
    address: str


class SuppliersUpdate(SuppliersBase):
    pass


class SuppliersInDBBase(SuppliersBase):
    id: Optional[int]
    user_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Suppliers(SuppliersInDBBase):
    pass


class SuppliersWithRelation(SuppliersInDBBase):
    owner: Optional[Users] = None


class SuppliersInDB(SuppliersInDBBase):
    pass


class ResponseSuppliers(BaseModel):
    count: int
    data: Optional[List[SuppliersWithRelation]]


# begin #
# ---write your code here--- #
# end #
