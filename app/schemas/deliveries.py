# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from pydantic import field_validator
from app.enum.order_status_enum import OrderStatusEnum
from .orders import Orders


class DeliveriesBase(BaseModel):
    order_id: Optional[int] = None
    deliverie_address: Optional[str] = None
    status: Optional[OrderStatusEnum] = None
    shipping_date: Optional[datetime] = None
    delivery_date: Optional[datetime] = None

    @field_validator('shipping_date', 'delivery_date', mode='before')
    def parse_datetime(cls, value):
        if value is None:
            return None
        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.replace('Z', '+00:00'))
            except ValueError:
                raise ValueError("Invalid datetime format")
        return value



class DeliveriesCreate(DeliveriesBase):
    deliverie_address: str


class DeliveriesUpdate(DeliveriesBase):
    pass


class DeliveriesInDBBase(DeliveriesBase):
    id: Optional[int]
    order_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Deliveries(DeliveriesInDBBase):
    pass


class DeliveriesWithRelation(DeliveriesInDBBase):
    order: Optional[Orders] = None


class DeliveriesInDB(DeliveriesInDBBase):
    pass


class ResponseDeliveries(BaseModel):
    count: int
    data: Optional[List[DeliveriesWithRelation]]


# begin #
# ---write your code here--- #
# end #
