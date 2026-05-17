def test_login_success(auth_client):
    response = auth_client.get('/wizard')
    assert response.status_code == 200
    assert b'Wizards' in response.data or b'wizard' in response.data.lower()


def test_login_bad_password(client):
    response = client.post('/account/login', data={
        'email': 'test@genesis.local',
        'password': 'wrongpassword',
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Invalid' in response.data or b'invalid' in response.data


def test_profile_page(auth_client):
    response = auth_client.get('/account/profile')
    assert response.status_code == 200
    assert b'Profile' in response.data or b'test@genesis.local' in response.data


def test_roles_page(auth_client):
    response = auth_client.get('/account/roles')
    assert response.status_code == 200
    assert b'Roles' in response.data


def test_logout(auth_client):
    response = auth_client.get('/account/logout', follow_redirects=True)
    assert response.status_code == 200
    # After logout, should see home page or login page
    assert b'logged out' in response.data.lower() or b'login' in response.data.lower()
