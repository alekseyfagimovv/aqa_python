import requests
from config.settings import settings

class ItemsClient:
    def __init__(self, token: str | None = None):
        self.base_url = settings.API_BASE_URL
        self.session = requests.Session()
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def create_item(self, title: str, description: str = "Test description"):
        return self.session.post(
            f"{self.base_url}/items/",
            json={"title": title, "description": description},
            timeout=settings.TIMEOUT,
        )

    def get_items(self):
        return self.session.get(f"{self.base_url}/items/", timeout=settings.TIMEOUT)

    def delete_item(self, item_id: str):
        return self.session.delete(f"{self.base_url}/items/{item_id}", timeout=settings.TIMEOUT)
