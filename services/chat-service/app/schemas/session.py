from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SessionCreateRequest(BaseModel):
    user_id: str | None = None
    title: str = "Cuộc trò chuyện mới"
    is_anonymous: bool = True


class SessionResponse(BaseModel):
    id: str
    user_id: str | None
    title: str
    status: str
    is_anonymous: bool
    created_at: datetime
    updated_at: datetime
    message_count: int = 0

    model_config = ConfigDict(from_attributes=True)


class SessionListResponse(BaseModel):
    items: list[SessionResponse]
    total: int
