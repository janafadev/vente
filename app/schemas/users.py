# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .roles import Roles


class UsersBase(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    role_id: Optional[int] = None
    is_active: Optional[bool] = None


class UsersCreate(UsersBase):
    email: str
    password: str
    address: str


class UsersUpdate(UsersBase):
    pass


class UsersInDBBase(UsersBase):
    id: Optional[int]
    role_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Users(UsersInDBBase):
    pass


class UsersWithRelation(UsersInDBBase):
    role: Optional[Roles] = None


class UsersInDB(UsersInDBBase):
    pass


class ResponseUsers(BaseModel):
    count: int
    data: Optional[List[UsersWithRelation]]


# begin #
# ---write your code here--- #
# end #
