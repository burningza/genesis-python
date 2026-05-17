import json


def test_api_health(client):
    response = client.get('/api/v1/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'


def test_api_individuals_requires_auth(client):
    response = client.get('/api/v1/individuals/test@test.com')
    assert response.status_code == 302  # redirect to login


def test_api_individuals_list(auth_client):
    response = auth_client.get('/api/v1/individuals/select-list')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)


def test_api_entities_list(auth_client):
    response = auth_client.get('/api/v1/entities')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)


def test_api_health_format(client):
    response = client.get('/api/v1/health')
    data = response.get_json()
    assert 'version' in data
    assert data['version'] == '1.0.0'
