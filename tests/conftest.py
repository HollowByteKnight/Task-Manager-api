import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import pytest
from app import create_app
from app.extensions import db

@pytest.fixture()
def app():
    test_app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "JWT_SECRET_KEY": "test-jwt-secret",
        "SECRET_KEY": "test-secret",
    })
    with test_app.app_context():
        db.create_all()
        yield test_app
        db.session.remove()
        db.drop_all()

@pytest.fixture()
def client(app):
    return app.test_client()

@pytest.fixture()
def auth_header(client):
    client.post("/api/auth/register", json={"email": "a@a.com", "password": "123456"})
    resp = client.post("/api/auth/login", json={"email": "a@a.com", "password": "123456"})
    token = resp.get_json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture()
def user_token(client):
    client.post(
        "/api/auth/register",
        json={"email": "user1@test.com", "password": "123456"},
    )
    resp = client.post(
        "/api/auth/login",
        json={"email": "user1@test.com", "password": "123456"},
    )
    return resp.get_json()["access_token"]


@pytest.fixture()
def other_user_token(client):
    client.post(
        "/api/auth/register",
        json={"email": "user2@test.com", "password": "123456"},
    )
    resp = client.post(
        "/api/auth/login",
        json={"email": "user2@test.com", "password": "123456"},
    )
    return resp.get_json()["access_token"]

