from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class WellbeingRead(BaseModel):
    id: UUID
    pseudonym_id: UUID
    score: float
    label: str | None
    generated_at: datetime

    model_config = ConfigDict(from_attributes=True)