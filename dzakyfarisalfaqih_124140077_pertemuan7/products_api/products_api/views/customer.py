from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas.customer import (
    CustomerCreateSchema,
    CustomerSchema,
    CustomerUpdateSchema,
)
from ..services.customer import CustomerService
from .utils import load_json_payload


@view_config(route_name='api_v1.customers', request_method='GET', renderer='json')
def get_customers(request):
    customers = CustomerService.get_all_customers(request.dbsession)
    return CustomerSchema(many=True).dump(customers)


@view_config(route_name='api_v1.customers', request_method='POST', renderer='json')
def create_customer(request):
    customer_data = load_json_payload(request, CustomerCreateSchema())
    if CustomerService.get_customer_by_email(request.dbsession, customer_data['email']):
        raise HTTPBadRequest(json={'errors': {'email': ['Customer with this email already exists']}})

    customer = CustomerService.create_customer(request.dbsession, customer_data)
    request.response.status = 201
    return CustomerSchema().dump(customer)


@view_config(route_name='api_v1.customer', request_method='GET', renderer='json')
def get_customer(request):
    customer = CustomerService.get_customer_by_id(
        request.dbsession,
        int(request.matchdict['id']),
    )
    if customer is None:
        raise HTTPNotFound()
    return CustomerSchema().dump(customer)


@view_config(route_name='api_v1.customer', request_method='PUT', renderer='json')
def update_customer(request):
    customer = CustomerService.get_customer_by_id(
        request.dbsession,
        int(request.matchdict['id']),
    )
    if customer is None:
        raise HTTPNotFound()

    update_data = load_json_payload(request, CustomerUpdateSchema())
    email = update_data.get('email')
    if email:
        existing_customer = CustomerService.get_customer_by_email(request.dbsession, email)
        if existing_customer and existing_customer.id != customer.id:
            raise HTTPBadRequest(json={'errors': {'email': ['Customer with this email already exists']}})

    updated_customer = CustomerService.update_customer(
        request.dbsession,
        customer,
        update_data,
    )
    return CustomerSchema().dump(updated_customer)


@view_config(route_name='api_v1.customer', request_method='DELETE')
def delete_customer(request):
    customer = CustomerService.get_customer_by_id(
        request.dbsession,
        int(request.matchdict['id']),
    )
    if customer is None:
        raise HTTPNotFound()

    CustomerService.delete_customer(request.dbsession, customer)
    return HTTPNoContent()
