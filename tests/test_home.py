def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'GENESIS' in response.data


def test_health_api(client):
    response = client.get('/api/v1/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert 'uptime_seconds' in data


def test_login_page(client):
    response = client.get('/account/login')
    assert response.status_code == 200
    assert b'Login' in response.data


def test_wizard_redirects_when_unauthenticated(client):
    response = client.get('/wizard')
    assert response.status_code == 302  # redirect to login


def test_404(client):
    response = client.get('/nonexistent-page')
    assert response.status_code == 404
