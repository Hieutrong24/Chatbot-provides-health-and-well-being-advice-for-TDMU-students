from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.utils.pseudonym import normalize_pseudonym_id


class MoodCreate(BaseModel):
    pseudonym_id: str = Field(min_length=8, max_length=64)
    mood_level: int = Field(ge=1, le=5)
    stress_level: int = Field(ge=1, le=5)
    energy_level: int = Field(ge=1, le=5)
    note: str | None = None

    @field_validator('pseudonym_id', mode='before')
    @classmethod
    def normalize_pseudonym(cls, value):
        return normalize_pseudonym_id(value)


class MoodRead(MoodCreate):
    id: UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)