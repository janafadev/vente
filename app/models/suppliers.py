# begin #
# ---write your code here--- #
# end #

from app.db.base_class import Base
from sqlalchemy import Column, ForeignKey, DateTime, func, select, case, or_, and_
from sqlalchemy.orm import relationship, column_property, aliased
from sqlalchemy import String, Integer, Text


class Suppliers(Base):
    __tablename__ = 'suppliers'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    contact_name = Column(String(255))
    email = Column(String(255))
    address = Column(Text, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'))

    # default column
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime)

    # Relations
    owner = relationship('Users', foreign_keys=[user_id])


# begin #
# ---write your code here--- #
# end #
