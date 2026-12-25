from pydantic import BaseModel

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ItemResponse(BaseModel):
    id: str
    title: str
    description: str | None = None
    owner_id: str
