from __future__ import annotations

from typing import Any

from pydantic import BaseModel


class WellbeingInsightOut(BaseModel):
    subject_id: str
    average_mood_score: float
    mood_trend: str
    wellbeing_status: str
    recommendations: list[str]
    resources: list[dict[str, Any]]
    risk_level: str
