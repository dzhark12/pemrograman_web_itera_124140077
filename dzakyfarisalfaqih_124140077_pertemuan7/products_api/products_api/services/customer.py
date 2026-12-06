from typing import List, Optional

from ..models.customer import Customer


class CustomerService:
    """Service for customer operations."""

    @staticmethod
    def get_all_customers(dbsession) -> List[Customer]:
        return dbsession.query(Customer).order_by(Customer.id).all()

    @staticmethod
    def get_customer_by_id(dbsession, customer_id: int) -> Optional[Customer]:
        return dbsession.get(Customer, customer_id)

    @staticmethod
    def get_customer_by_email(dbsession, email: str) -> Optional[Customer]:
        return dbsession.query(Customer).filter(Customer.email == email).first()

    @staticmethod
    def create_customer(dbsession, customer_data: dict) -> Customer:
        customer = Customer(**customer_data)
        dbsession.add(customer)
        dbsession.flush()
        return customer

    @staticmethod
    def update_customer(dbsession, customer: Customer, update_data: dict) -> Customer:
        for field, value in update_data.items():
            setattr(customer, field, value)
        dbsession.flush()
        return customer

    @staticmethod
    def delete_customer(dbsession, customer: Customer) -> None:
        dbsession.delete(customer)
        dbsession.flush()
