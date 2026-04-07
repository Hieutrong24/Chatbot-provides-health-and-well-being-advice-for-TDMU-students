from datetime import datetime

from pydantic import BaseModel


class MessageOut(BaseModel):
    message: str
    timestamp: datetime | None = None
