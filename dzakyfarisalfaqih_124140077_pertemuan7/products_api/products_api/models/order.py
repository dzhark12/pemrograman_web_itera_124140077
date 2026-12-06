from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Order(BaseModel):
    """An order belonging to a customer."""

    __tablename__ = 'orders'

    customer_id = Column(Integer, ForeignKey('customers.id'), nullable=False, index=True)
    item_name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    status = Column(String(20), nullable=False, default='pending')
    customer = relationship('Customer', back_populates='orders')

    def __repr__(self):
        return f"<Order(item_name='{self.item_name}', customer_id={self.customer_id})>"

