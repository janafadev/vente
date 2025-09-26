# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .orders import Orders
from .products import Products


class OrderDetailsBase(BaseModel):
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None


class OrderDetailsCreate(OrderDetailsBase):
    pass


class OrderDetailsUpdate(OrderDetailsBase):
    pass


class OrderDetailsInDBBase(OrderDetailsBase):
    id: Optional[int]
    order_id: Optional[int]
    product_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class OrderDetails(OrderDetailsInDBBase):
    pass


class OrderDetailsWithRelation(OrderDetailsInDBBase):
    order: Optional[Orders] = None
    product: Optional[Products] = None


class OrderDetailsInDB(OrderDetailsInDBBase):
    pass


class ResponseOrderDetails(BaseModel):
    count: int
    data: Optional[List[OrderDetailsWithRelation]]


# begin #
# ---write your code here--- #
# end #
