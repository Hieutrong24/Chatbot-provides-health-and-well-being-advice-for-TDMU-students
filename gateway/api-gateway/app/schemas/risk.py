from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class RiskAnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=3000)


class RiskAnalyzeOut(BaseModel):
    level: str
    score: int
    reasons: list[str]
    recommended_action: str
    requires_escalation: bool
    emergency_contacts: list[dict[str, Any]]
