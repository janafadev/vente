# begin #
# ---write your code here--- #
# end #

from app.db.base_class import Base
from sqlalchemy import Column, ForeignKey, DateTime, func, select, case, or_, and_
from sqlalchemy.orm import relationship, column_property, aliased
from sqlalchemy import String, Integer, Text, Float


class Products(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    description = Column(Text)
    price = Column(Float, nullable=False)
    categories_id = Column(Integer, ForeignKey('categories.id'))
    # supplier_id = Column(Integer, ForeignKey('suppliers.id'))
    stock = Column(Integer)

    # default column
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime)

    # Relations
    categorie = relationship('Categories', foreign_keys=[categories_id])
    images = relationship('Images')
    # supplier = relationship('Suppliers', foreign_keys=[supplier_id])


# begin #
# ---write your code here--- #
# end #
