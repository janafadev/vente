# begin #
# ---write your code here--- #
# end #

from app.db.base_class import Base
from sqlalchemy import Column, ForeignKey, DateTime, func, select, case, or_, and_
from sqlalchemy.orm import relationship, column_property, aliased
from sqlalchemy import String, Integer, Enum, Float
from app.enum.payement_enum import PayementEnum


class Payements(Base):
    __tablename__ = 'payements'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    amount = Column(Float)
    payement_method = Column(String(255))
    status = Column(Enum(PayementEnum))

    # default column
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime)

    # Relations
    order = relationship('Orders', foreign_keys=[order_id])


# begin #
# ---write your code here--- #
# end #
