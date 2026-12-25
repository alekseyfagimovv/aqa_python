from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    API_BASE_URL: str = "http://localhost:8000/api/v1"
    UI_BASE_URL: str = "http://localhost:5173"
    SUPERUSER_EMAIL: str = "admin@example.com"
    SUPERUSER_PASSWORD: str = "changethis"
    TIMEOUT: int = 10

settings = Settings()
