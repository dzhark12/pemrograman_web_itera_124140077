from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Customer(BaseModel):
    """A customer who can place orders."""

    __tablename__ = 'customers'

    name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    orders = relationship(
        'Order',
        back_populates='customer',
        cascade='all, delete-orphan',
    )

    def __repr__(self):
        return f"<Customer(name='{self.name}', email='{self.email}')>"
