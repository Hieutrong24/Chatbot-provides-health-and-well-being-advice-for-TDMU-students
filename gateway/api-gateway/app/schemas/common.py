from __future__ import annotations

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class Meta(BaseModel):
    request_id: str | None = None
    timestamp: str | None = None
    code: str | None = None
    details: Any | None = None


class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Any | None = None
    meta: Meta


class PaginatedResult(BaseModel):
    items: list[Any]
    total: int


class HealthStatus(BaseModel):
    service: str
    status: str
    checked_at: datetime


class UserPrincipal(BaseModel):
    id: str
    email: str | None = None
    role: str = "user"
    is_anonymous: bool = False
    anon_session_id: str | None = None
    pseudonym_id: UUID | None = None

    model_config = ConfigDict(extra="allow")