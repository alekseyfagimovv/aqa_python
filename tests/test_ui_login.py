import pytest
from config.settings import settings
from pages.login_page import LoginPage

@pytest.mark.ui
def test_ui_admin_login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(settings.SUPERUSER_EMAIL, settings.SUPERUSER_PASSWORD)
    page.wait_for_url(f"{settings.UI_BASE_URL}/")
    assert page.url == f"{settings.UI_BASE_URL}/"
