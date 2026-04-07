from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, field_validator

from app.utils.pseudonym import normalize_pseudonym_id


class ConsentCreate(BaseModel):
    pseudonym_id: str
    consent_version: str = '1.0'
    accepted: bool
    scope: str

    @field_validator('pseudonym_id', mode='before')
    @classmethod
    def normalize_pseudonym(cls, value):
        return normalize_pseudonym_id(value)


class ConsentRead(BaseModel):
    id: UUID
    pseudonym_id: UUID
    consent_version: str
    accepted: bool
    scope: str
    accepted_at: datetime | None

    model_config = ConfigDict(from_attributes=True)