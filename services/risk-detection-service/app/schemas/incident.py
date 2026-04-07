from datetime import datetime

from pydantic import BaseModel


class IncidentCreate(BaseModel):
    session_id: str
    severity: str
    summary: str


class IncidentResponse(BaseModel):
    id: str
    session_id: str | None
    severity: str
    status: str
    summary: str | None
    created_at: datetime

    model_config = {"from_attributes": True}
