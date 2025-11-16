from datetime import datetime
from typing import Any, List, Optional
from .country import Country
from pydantic import BaseModel, ConfigDict, EmailStr
from .roles import Roles

class UsersBase(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    role_id: Optional[int] = None
    country_id: Optional[int] = None
    city: Optional[str] = None
    postal_code: Optional[int] = None
    is_active: Optional[bool] = None

class UsersCreate(UsersBase):
    email: EmailStr
    address: str
    password: str

class UsersUpdate(UsersBase):
    password: Optional[str] = None

class UsersInDBBase(UsersBase):
    id: Optional[int]
    role_id: Optional[int]
    country_id: Optional[int]
    model_config = ConfigDict(from_attributes=True)

class Users(UsersInDBBase):
    pass

class UsersWithRelation(UsersInDBBase):
    role: Optional[Roles] = None
    country: Optional[Country] = None

class UsersInDB(UsersInDBBase):
    pass

class ResponseUsers(BaseModel):
    count: int
    data: Optional[List[UsersWithRelation]]

# --- Admin Schemas --- #
class UsersCreateAdmin(UsersCreate):
    role_id: int

class UsersUpdateAdmin(UsersUpdate):
    role_id: Optional[int] = None
    is_active: Optional[bool] = None

class UsersResponseAdmin(UsersWithRelation):
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class ResponseUsersAdmin(BaseModel):
    count: int
    data: Optional[List[UsersResponseAdmin]]

# --- Client Schemas --- #
class UsersRegister(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    address: str
    phone: Optional[str] = None

class UsersProfileUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None

class UsersProfileResponse(UsersInDBBase):
    created_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

# --- Authentication Schemas --- #
class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
    user_id: Optional[int] = None

# --- Common Response Schemas --- #
class Msg(BaseModel):
    msg: str