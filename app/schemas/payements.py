# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from app.enum.deliverie_enum import DeliverieEnum
from .orders import Orders


class PayementsBase(BaseModel):
    order_id: Optional[int] = None
    amount: Optional[float] = None
    payement_method: Optional[str] = None
    status: Optional[DeliverieEnum] = None


class PayementsCreate(PayementsBase):
    pass


class PayementsUpdate(PayementsBase):
    pass


class PayementsInDBBase(PayementsBase):
    id: Optional[int]
    order_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Payements(PayementsInDBBase):
    pass


class PayementsWithRelation(PayementsInDBBase):
    order: Optional[Orders] = None


class PayementsInDB(PayementsInDBBase):
    pass


class ResponsePayements(BaseModel):
    count: int
    data: Optional[List[PayementsWithRelation]]


# begin #
# ---write your code here--- #
# end #
