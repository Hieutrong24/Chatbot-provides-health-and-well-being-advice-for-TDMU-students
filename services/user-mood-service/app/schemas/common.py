from datetime import datetime

from pydantic import BaseModel


class MessageResponse(BaseModel):
    message: str


class TimestampedSchema(BaseModel):
    created_at: datetime | None = None
