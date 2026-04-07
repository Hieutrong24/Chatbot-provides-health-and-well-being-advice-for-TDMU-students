from pydantic import BaseModel


class RiskScore(BaseModel):
    keyword_score: float
    classifier_score: float
    final_score: float
    severity: str
