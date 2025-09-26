# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .users import Users
from .products import Products


class CartesBase(BaseModel):
    user_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[int] = None


class CartesCreate(CartesBase):
    quantity: int


class CartesUpdate(CartesBase):
    pass


class CartesInDBBase(CartesBase):
    id: Optional[int]
    user_id: Optional[int]
    product_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Cartes(CartesInDBBase):
    pass


class CartesWithRelation(CartesInDBBase):
    user: Optional[Users] = None
    product: Optional[Products] = None


class CartesInDB(CartesInDBBase):
    pass


class ResponseCartes(BaseModel):
    count: int
    data: Optional[List[CartesWithRelation]]


# begin #
# ---write your code here--- #
# end #
