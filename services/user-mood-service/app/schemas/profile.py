from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.utils.pseudonym import normalize_pseudonym_id


class ProfileCreate(BaseModel):
    pseudonym_id: str = Field(min_length=8, max_length=64)
    display_name: str | None = None
    age_range: str | None = None
    faculty: str | None = None
    year_of_study: str | None = None
    notes: str | None = None

    @field_validator('pseudonym_id', mode='before')
    @classmethod
    def normalize_pseudonym(cls, value):
        return normalize_pseudonym_id(value)


class ProfileUpdate(BaseModel):
    display_name: str | None = None
    age_range: str | None = None
    faculty: str | None = None
    year_of_study: str | None = None
    notes: str | None = None
    is_active: bool | None = None


class ProfileRead(ProfileCreate):
    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)