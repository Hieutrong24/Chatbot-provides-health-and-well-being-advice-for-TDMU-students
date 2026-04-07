from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class CreateSessionRequest(BaseModel):
    title: str | None = Field(default=None, max_length=120)


class SessionOut(BaseModel):
    id: str
    subject_id: str
    title: str
    created_at: datetime
    updated_at: datetime
    message_count: int = 0


class SessionMessageOut(BaseModel):
    role: str
    content: str
    created_at: datetime
