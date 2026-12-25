import requests
from config.settings import settings

class AuthClient:
    def __init__(self):
        self.base_url = settings.API_BASE_URL
        self.session = requests.Session()

    def login(self, username: str, password: str):
        return self.session.post(
            f"{self.base_url}/login/access-token",
            data={"username": username, "password": password},
            timeout=settings.TIMEOUT,
        )
