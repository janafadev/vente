# begin #
# ---write your code here--- #
# end #

from app.db.base_class import Base
from sqlalchemy import Column, ForeignKey, DateTime, func, select, case, or_, and_
from sqlalchemy.orm import relationship, column_property, aliased
from sqlalchemy import Text, Integer, Enum, DateTime
from app.enum.deliverie_enum import DeliverieEnum


class Deliveries(Base):
    __tablename__ = 'deliveries'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    deliverie_address = Column(Text, nullable=False)
    status = Column(Enum(DeliverieEnum))
    shipping_date = Column(DateTime)
    delivery_date = Column(DateTime)

    # default column
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime)

    # Relations
    order = relationship('Orders', foreign_keys=[order_id])


# begin #
# ---write your code here--- #
# end #
