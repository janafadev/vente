# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator


class CountryBase(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None


class CountryCreate(CountryBase):
    name: str
    code: str


class CountryUpdate(CountryBase):
    pass


class CountryInDBBase(CountryBase):
    id: Optional[int]
    model_config = ConfigDict(from_attributes=True)


class Country(CountryInDBBase):
    pass


class CountryWithRelation(CountryInDBBase):
    pass


class CountryInDB(CountryInDBBase):
    pass


class ResponseCountry(BaseModel):
    count: int
    data: Optional[List[CountryWithRelation]]


# begin #
# ---write your code here--- #
# end #
