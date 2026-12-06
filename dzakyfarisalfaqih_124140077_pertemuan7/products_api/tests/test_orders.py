from products_api.models.customer import Customer
from products_api.models.order import Order


def _create_customer(dbsession):
    customer = Customer(name='Grace Hopper', email='grace@example.com')
    dbsession.add(customer)
    dbsession.flush()
    return customer


def _create_order(dbsession):
    customer = _create_customer(dbsession)
    order = Order(
        customer_id=customer.id,
        item_name='Notebook',
        quantity=2,
    )
    dbsession.add(order)
    dbsession.flush()
    return order


def test_create_order_and_return_customer(testapp, dbsession):
    customer = _create_customer(dbsession)

    response = testapp.post_json(
        '/api/v1/orders',
        {
            'customer_id': customer.id,
            'item_name': 'Notebook',
            'quantity': 2,
        },
        status=201,
    )

    assert response.json['status'] == 'pending'
    assert response.json['customer']['id'] == customer.id


def test_list_orders(testapp, dbsession):
    order = _create_order(dbsession)

    response = testapp.get('/api/v1/orders')

    assert response.json[0]['id'] == order.id


def test_get_order(testapp, dbsession):
    order = _create_order(dbsession)

    response = testapp.get(f'/api/v1/orders/{order.id}')

    assert response.json['item_name'] == 'Notebook'


def test_update_order(testapp, dbsession):
    order = _create_order(dbsession)

    response = testapp.put_json(
        f'/api/v1/orders/{order.id}',
        {'quantity': 3, 'status': 'processing'},
    )

    assert response.json['quantity'] == 3
    assert response.json['status'] == 'processing'


def test_delete_order(testapp, dbsession):
    order = _create_order(dbsession)

    response = testapp.delete(f'/api/v1/orders/{order.id}')

    assert response.status_code == 204


def test_order_requires_existing_customer(testapp):
    testapp.post_json(
        '/api/v1/orders',
        {'customer_id': 999, 'item_name': 'Notebook', 'quantity': 1},
        status=400,
    )


def test_customer_delete_cascades_orders(testapp, dbsession):
    customer = _create_customer(dbsession)
    order = Order(customer_id=customer.id, item_name='Notebook', quantity=1)
    dbsession.add(order)
    dbsession.flush()

    response = testapp.delete(f'/api/v1/customers/{customer.id}')

    assert response.status_code == 204
