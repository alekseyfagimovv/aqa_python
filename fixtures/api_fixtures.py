import pytest
from clients.auth_client import AuthClient
from clients.items_client import ItemsClient
from config.settings import settings

@pytest.fixture(scope="session")
def auth_client():
    return AuthClient()

@pytest.fixture(scope="session")
def auth_token(auth_client):
    res = auth_client.login(settings.SUPERUSER_EMAIL, settings.SUPERUSER_PASSWORD)
    assert res.status_code == 200
    return res.json()["access_token"]

@pytest.fixture(scope="session")
def items_client(auth_token):
    return ItemsClient(token=auth_token)

@pytest.fixture(scope="session")
def unauth_items_client():
    return ItemsClient(token=None)
