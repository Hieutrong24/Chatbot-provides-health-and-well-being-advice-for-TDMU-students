from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class MoodEntryCreate(BaseModel):
    score: int = Field(ge=1, le=10)
    emotion: str = Field(min_length=2, max_length=64)
    note: str | None = Field(default=None, max_length=500)


class MoodEntryOut(BaseModel):
    id: str
    subject_id: str
    score: int
    emotion: str
    note: str | None = None
    created_at: datetime
