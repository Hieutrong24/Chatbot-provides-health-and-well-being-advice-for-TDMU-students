from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class SessionOut(BaseModel):
    id: UUID
    device_label: str | None = None
    issued_at: datetime
    expires_at: datetime
    revoked_at: datetime | None = None
    is_current: bool = False


class SessionListOut(BaseModel):
    items: list[SessionOut]
