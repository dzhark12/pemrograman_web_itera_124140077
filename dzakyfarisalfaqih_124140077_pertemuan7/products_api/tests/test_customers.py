from products_api.models.customer import Customer


def _create_customer(dbsession, email='ada@example.com'):
    customer = Customer(name='Ada Lovelace', email=email)
    dbsession.add(customer)
    dbsession.flush()
    return customer


def test_create_customer(testapp):
    response = testapp.post_json(
        '/api/v1/customers',
        {'name': 'Ada Lovelace', 'email': 'ada@example.com'},
        status=201,
    )

    assert response.json['name'] == 'Ada Lovelace'
    assert response.json['email'] == 'ada@example.com'


def test_list_customers(testapp, dbsession):
    customer = _create_customer(dbsession)

    response = testapp.get('/api/v1/customers')

    assert response.json[0]['id'] == customer.id


def test_get_customer(testapp, dbsession):
    customer = _create_customer(dbsession)

    response = testapp.get(f'/api/v1/customers/{customer.id}')

    assert response.json['email'] == customer.email


def test_update_customer(testapp, dbsession):
    customer = _create_customer(dbsession)

    response = testapp.put_json(
        f'/api/v1/customers/{customer.id}',
        {'name': 'Ada Byron'},
    )

    assert response.json['name'] == 'Ada Byron'


def test_delete_customer(testapp, dbsession):
    customer = _create_customer(dbsession)

    response = testapp.delete(f'/api/v1/customers/{customer.id}')

    assert response.status_code == 204


def test_customer_rejects_invalid_data(testapp):
    testapp.post_json(
        '/api/v1/customers',
        {'name': 'A', 'email': 'not-an-email'},
        status=400,
    )


def test_customer_email_must_be_unique(testapp, dbsession):
    _create_customer(dbsession)

    testapp.post_json(
        '/api/v1/customers',
        {'name': 'Another Ada', 'email': 'ada@example.com'},
        status=400,
    )
