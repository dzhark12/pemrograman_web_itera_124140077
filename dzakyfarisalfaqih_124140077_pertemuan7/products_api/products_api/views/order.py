from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent, HTTPNotFound
from pyramid.view import view_config

from ..schemas.order import OrderCreateSchema, OrderSchema, OrderUpdateSchema
from ..services.customer import CustomerService
from ..services.order import OrderService
from .utils import load_json_payload


def _validate_customer_exists(dbsession, customer_id):
    if CustomerService.get_customer_by_id(dbsession, customer_id) is None:
        raise HTTPBadRequest(
            json={'errors': {'customer_id': ['Customer does not exist']}}
        )


@view_config(route_name='api_v1.orders', request_method='GET', renderer='json')
def get_orders(request):
    orders = OrderService.get_all_orders(request.dbsession)
    return OrderSchema(many=True).dump(orders)


@view_config(route_name='api_v1.orders', request_method='POST', renderer='json')
def create_order(request):
    order_data = load_json_payload(request, OrderCreateSchema())
    _validate_customer_exists(request.dbsession, order_data['customer_id'])

    order = OrderService.create_order(request.dbsession, order_data)
    request.response.status = 201
    return OrderSchema().dump(order)


@view_config(route_name='api_v1.order', request_method='GET', renderer='json')
def get_order(request):
    order = OrderService.get_order_by_id(request.dbsession, int(request.matchdict['id']))
    if order is None:
        raise HTTPNotFound()
    return OrderSchema().dump(order)


@view_config(route_name='api_v1.order', request_method='PUT', renderer='json')
def update_order(request):
    order = OrderService.get_order_by_id(request.dbsession, int(request.matchdict['id']))
    if order is None:
        raise HTTPNotFound()

    update_data = load_json_payload(request, OrderUpdateSchema())
    if 'customer_id' in update_data:
        _validate_customer_exists(request.dbsession, update_data['customer_id'])

    updated_order = OrderService.update_order(
        request.dbsession,
        order,
        update_data,
    )
    return OrderSchema().dump(updated_order)


@view_config(route_name='api_v1.order', request_method='DELETE')
def delete_order(request):
    order = OrderService.get_order_by_id(request.dbsession, int(request.matchdict['id']))
    if order is None:
        raise HTTPNotFound()

    OrderService.delete_order(request.dbsession, order)
    return HTTPNoContent()
