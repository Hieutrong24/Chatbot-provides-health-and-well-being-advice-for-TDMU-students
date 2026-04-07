from app.schemas.risk_score import RiskScore
from app.services.classifier_service import ClassifierService
from app.services.keyword_detector import KeywordDetector
from app.services.severity_service import SeverityService
from app.utils.risk_utils import clamp_score


class RiskEngine:
    def __init__(
        self,
        keyword_detector: KeywordDetector | None = None,
        classifier_service: ClassifierService | None = None,
        severity_service: SeverityService | None = None,
    ) -> None:
        self.keyword_detector = keyword_detector or KeywordDetector()
        self.classifier_service = classifier_service or ClassifierService()
        self.severity_service = severity_service or SeverityService()

    def evaluate(self, message: str) -> RiskScore:
        keyword_score = self.keyword_detector.score(message)
        classifier_score = self.classifier_service.score(message)
        final_score = clamp_score(max(keyword_score, classifier_score))
        severity = self.severity_service.level(final_score)

        return RiskScore(
            keyword_score=keyword_score,
            classifier_score=classifier_score,
            final_score=final_score,
            severity=severity,
        )

    def recommended_action(self, severity: str) -> str:
        return self.severity_service.action(severity)
