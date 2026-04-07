from pydantic import BaseModel, Field, field_validator

from app.schemas.risk_score import RiskScore


class ScreeningRequest(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1)

    @field_validator("session_id", "message")
    @classmethod
    def validate_non_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("must not be blank")
        return cleaned


class ScreeningResponse(BaseModel):
    incident_id: str | None
    escalation_required: bool
    score: RiskScore
    recommended_action: str
