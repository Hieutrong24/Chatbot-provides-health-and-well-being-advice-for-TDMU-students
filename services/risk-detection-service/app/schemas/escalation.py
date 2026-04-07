from pydantic import BaseModel, Field, field_validator


class EscalationRequest(BaseModel):
    incident_id: str = Field(min_length=1)
    channel: str = Field(min_length=1)
    note: str = Field(min_length=1)

    @field_validator("channel", "note", "incident_id")
    @classmethod
    def validate_non_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("must not be blank")
        return cleaned


class EscalationResponse(BaseModel):
    incident_id: str
    action: str
    channel: str
    note: str
