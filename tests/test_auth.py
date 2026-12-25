import pytest
from config.settings import settings
from models.schemas import TokenResponse

@pytest.mark.api
def test_login_success(auth_client):
    res = auth_client.login(settings.SUPERUSER_EMAIL, settings.SUPERUSER_PASSWORD)
    assert res.status_code == 200
    token = TokenResponse(**res.json())
    assert token.access_token

@pytest.mark.api
@pytest.mark.security
def test_login_invalid_password(auth_client):
    res = auth_client.login(settings.SUPERUSER_EMAIL, "wrong_password_123")
    assert res.status_code == 400
