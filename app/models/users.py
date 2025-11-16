# begin #
# ---write your code here--- #
# end #

from app.db.base_class import Base
from sqlalchemy import Column, ForeignKey, DateTime, func, select, case, or_, and_
from sqlalchemy.orm import relationship, column_property, aliased
from sqlalchemy import String, Boolean, Integer, Text


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    first_name = Column(String(255))
    last_name = Column(String(255), unique=True, index=True)
    email = Column(String(255), nullable=False, unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    address = Column(Text, nullable=False)
    city = Column(Text, nullable=False)
    postal_code = Column(Integer, nullable=False)
    country_id = Column(Integer, ForeignKey('country.id'))
    phone = Column(String(255))
    role_id = Column(Integer, ForeignKey('roles.id'))
    is_active = Column(Boolean)

    # default column
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime)

    # Relations
    role = relationship('Roles', foreign_keys=[role_id])
    country = relationship('Country', foreign_keys=[country_id])


# begin #
# ---write your code here--- #
# end #
