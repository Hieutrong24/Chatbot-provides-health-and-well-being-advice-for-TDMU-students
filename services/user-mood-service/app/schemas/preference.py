from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.utils.pseudonym import normalize_pseudonym_id


class PreferenceUpsert(BaseModel):
    pseudonym_id: str = Field(min_length=8, max_length=64)
    preferred_tone: str = 'empathetic'
    allow_notifications: bool = False
    language: str = 'vi'

    @field_validator('pseudonym_id', mode='before')
    @classmethod
    def normalize_pseudonym(cls, value):
        return normalize_pseudonym_id(value)


class PreferenceRead(PreferenceUpsert):
    id: int
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
