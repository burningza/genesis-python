import pytest
from app import create_app, db as _db
from models.user_account import UserAccount
from werkzeug.security import generate_password_hash


@pytest.fixture
def app():
    app = create_app('test')
    with app.app_context():
        _db.create_all()

        # Seed a test user
        user = UserAccount(
            public_email='test@genesis.local',
            password_hash=generate_password_hash('test123'),
            display_name='Tester',
            role='Administrator',
        )
        _db.session.add(user)
        _db.session.commit()

        yield app
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_client(client):
    """Client with an active session logged in as test user."""
    with client:
        client.post('/account/login', data={
            'email': 'test@genesis.local',
            'password': 'test123',
        })
        yield client
