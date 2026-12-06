from typing import List, Optional

from ..models.order import Order


class OrderService:
    """Service for order operations."""

    @staticmethod
    def get_all_orders(dbsession) -> List[Order]:
        return dbsession.query(Order).order_by(Order.id).all()

    @staticmethod
    def get_order_by_id(dbsession, order_id: int) -> Optional[Order]:
        return dbsession.get(Order, order_id)

    @staticmethod
    def create_order(dbsession, order_data: dict) -> Order:
        order = Order(**order_data)
        dbsession.add(order)
        dbsession.flush()
        return order

    @staticmethod
    def update_order(dbsession, order: Order, update_data: dict) -> Order:
        for field, value in update_data.items():
            setattr(order, field, value)
        dbsession.flush()
        return order

    @staticmethod
    def delete_order(dbsession, order: Order) -> None:
        dbsession.delete(order)
        dbsession.flush()
