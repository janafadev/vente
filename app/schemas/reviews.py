# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .products import Products
from .users import Users


class ReviewsBase(BaseModel):
    product_id: Optional[int] = None
    user_id: Optional[int] = None
    rating: Optional[int] = None
    comment: Optional[str] = None


class ReviewsCreate(ReviewsBase):
    pass


class ReviewsUpdate(ReviewsBase):
    pass


class ReviewsInDBBase(ReviewsBase):
    id: Optional[int]
    product_id: Optional[int]
    user_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Reviews(ReviewsInDBBase):
    pass


class ReviewsWithRelation(ReviewsInDBBase):
    product: Optional[Products] = None
    user: Optional[Users] = None


class ReviewsInDB(ReviewsInDBBase):
    pass


class ResponseReviews(BaseModel):
    count: int
    data: Optional[List[ReviewsWithRelation]]


# begin #
# ---write your code here--- #
# end #
