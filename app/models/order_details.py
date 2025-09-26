# begin #
# ---write your code here--- #
# end #

from app.db.base_class import Base
from sqlalchemy import Column, ForeignKey, DateTime, func, select, case, or_, and_
from sqlalchemy.orm import relationship, column_property, aliased
from sqlalchemy import Integer, Float


class OrderDetails(Base):
    __tablename__ = 'order_details'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer)
    unit_price = Column(Float)

    # default column
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime)

    # Relations
    order = relationship('Orders', foreign_keys=[order_id])
    product = relationship('Products', foreign_keys=[product_id])


# begin #
# ---write your code here--- #
# end #
