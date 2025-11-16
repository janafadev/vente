# begin #
# ---write your code here--- #
# end #

from datetime import datetime, time, date
from typing import Any
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, field_validator
from .categories import Categories
# from .suppliers import Suppliers


class ProductsBase(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    categories_id: Optional[int] = None
    # supplier_id: Optional[int] = None
    stock: Optional[int] = None


class ProductsCreate(ProductsBase):
    name: str
    price: float
    categories_id: int
    # supplier_id: Optional[int] = None  # Sera automatiquement défini par le système


class ProductsUpdate(ProductsBase):
    pass


class ProductsInDBBase(ProductsBase):
    id: Optional[int]
    categories_id: Optional[int]
    # supplier_id: Optional[int]

    model_config = ConfigDict(from_attributes=True)


class Products(ProductsInDBBase):
    pass


class ProductsWithRelation(ProductsInDBBase):
    categorie: Optional[Categories] = None
    images: Optional[List[Any]] = None
    # supplier: Optional[Suppliers] = None


class ProductsInDB(ProductsInDBBase):
    pass


class ResponseProducts(BaseModel):
    count: int
    data: Optional[List[ProductsWithRelation]]


# begin #
# ---write your code here--- #
# end #
