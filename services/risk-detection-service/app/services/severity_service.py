from app.core.config import settings


class SeverityService:
    def level(self, score: float) -> str:
        if score >= settings.risk_high_threshold:
            return "high"
        if score >= settings.risk_medium_threshold:
            return "medium"
        return "low"

    def action(self, severity: str) -> str:
        if severity == "high":
            return "escalate_immediately"
        if severity == "medium":
            return "offer_human_support"
        return "provide_self_help_resources"
