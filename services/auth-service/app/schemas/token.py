from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.schemas.auth import UserOut


class RefreshTokenRequest(BaseModel):
    refresh_token: str
    device_label: str | None = None


class TokenPairOut(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'
    expires_in: int
    expires_at: datetime
    session_id: UUID
    user: UserOut
