from datetime import datetime

from pydantic import BaseModel, Field


class FeedbackCreateRequest(BaseModel):
    conversation_id: str
    rating: int = Field(ge=1, le=5)
    comment: str | None = None


class FeedbackResponse(BaseModel):
    id: str
    conversation_id: str
    rating: int
    comment: str | None
    created_at: datetime

    class Config:
        from_attributes = True
