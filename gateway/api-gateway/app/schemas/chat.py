from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ChatMessageRequest(BaseModel):
    session_id: str | None = None
    message: str = Field(min_length=1, max_length=2000)


class Citation(BaseModel):
    id: str
    title: str
    excerpt: str


class RiskSummary(BaseModel):
    level: str
    score: int
    requires_escalation: bool


class ChatMessageResponse(BaseModel):
    session_id: str
    reply: str
    citations: list[Citation]
    risk: RiskSummary
    created_at: datetime
    metadata: dict[str, Any] = Field(default_factory=dict)
