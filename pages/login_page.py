from playwright.sync_api import Page
from config.settings import settings

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input = page.get_by_placeholder("Email")
        self.password_input = page.get_by_placeholder("Password")
        self.submit_btn = page.get_by_role("button", name="Log In")

    def open(self):
        self.page.goto(f"{settings.UI_BASE_URL}/login")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_btn.click()
