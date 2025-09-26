# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .products import Products


class ImagesBase(BaseModel):
    image_link: Optional[str] = None
    product_id: Optional[int] = None


class ImagesCreate(ImagesBase):
    image_link: str


class ImagesUpdate(ImagesBase):
    pass


class ImagesInDBBase(ImagesBase):
    id: Optional[int]
    product_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Images(ImagesInDBBase):
    pass


class ImagesWithRelation(ImagesInDBBase):
    product: Optional[Products] = None


class ImagesInDB(ImagesInDBBase):
    pass


class ResponseImages(BaseModel):
    count: int
    data: Optional[List[ImagesWithRelation]]


# begin #
# ---write your code here--- #
# end #
