# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from pydantic import field_validator
from .users import Users


class OrdersBase(BaseModel):
    user_id: Optional[int] = None
    order_date: Optional[datetime] = None
    status: Optional[Any] = None

    @field_validator('order_date', mode='before')
    def parse_datetime(cls, value):
        if value is None:
            return None
        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.replace('Z', '+00:00'))
            except ValueError:
                raise ValueError("Invalid datetime format")
        return value



class OrdersCreate(OrdersBase):
    order_date: datetime


class OrdersUpdate(OrdersBase):
    pass


class OrdersInDBBase(OrdersBase):
    id: Optional[int]
    user_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Orders(OrdersInDBBase):
    pass


class OrdersWithRelation(OrdersInDBBase):
    user: Optional[Users] = None


class OrdersInDB(OrdersInDBBase):
    pass


class ResponseOrders(BaseModel):
    count: int
    data: Optional[List[OrdersWithRelation]]


# begin #
# ---write your code here--- #
# end #
