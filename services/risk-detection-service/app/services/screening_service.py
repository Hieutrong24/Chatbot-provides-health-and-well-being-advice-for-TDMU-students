import hashlib

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.exceptions import PersistenceError
from app.models.risk_screening import RiskScreening
from app.repositories.incident_repository import IncidentRepository
from app.repositories.signal_repository import SignalRepository
from app.schemas.screening import ScreeningRequest, ScreeningResponse
from app.services.risk_engine import RiskEngine
from app.utils.pii_masker import mask_sensitive_text


class ScreeningService:
    def __init__(
        self,
        db: Session,
        risk_engine: RiskEngine,
        signal_repository: SignalRepository,
        incident_repository: IncidentRepository,
    ) -> None:
        self.db = db
        self.risk_engine = risk_engine
        self.signal_repository = signal_repository
        self.incident_repository = incident_repository

    def screen(self, payload: ScreeningRequest) -> ScreeningResponse:
        score = self.risk_engine.evaluate(payload.message)
        sanitized_message = mask_sensitive_text(payload.message)
        incident_id: str | None = None

        try:
            screening = RiskScreening(
                session_id=payload.session_id,
                screening_source='chat_message',
                input_hash=hashlib.sha256(payload.message.encode('utf-8')).hexdigest(),
                input_excerpt_masked=sanitized_message[:500],
                risk_score=int(round(score.final_score * 100)),
                risk_level=score.severity,
                confidence_score=int(round(max(score.keyword_score, score.classifier_score) * 100)),
                decision={
                    'keyword_score': score.keyword_score,
                    'classifier_score': score.classifier_score,
                    'recommended_action': self.risk_engine.recommended_action(score.severity),
                },
            )
            self.db.add(screening)
            self.db.flush()
            self.db.refresh(screening)

            self.signal_repository.create(
                screening_id=screening.id,
                signal_type='hybrid',
                signal_label='combined_score',
                matched_text_masked=sanitized_message,
                score=int(round(score.final_score * 100)),
                extra_metadata={
                    'keyword_score': score.keyword_score,
                    'classifier_score': score.classifier_score,
                },
            )

            if score.severity in {'medium', 'high'}:
                summary = self._build_summary(sanitized_message)
                incident = self.incident_repository.find_latest_active(
                    session_id=payload.session_id,
                    severity=score.severity,
                    summary=summary,
                )
                if incident is None:
                    incident = self.incident_repository.create(
                        session_id=payload.session_id,
                        trigger_screening_id=screening.id,
                        latest_screening_id=screening.id,
                        incident_type='distress_general',
                        highest_risk_level=score.severity,
                        incident_status='open',
                        resolution_note=summary,
                    )
                else:
                    incident.latest_screening_id = screening.id
                    incident.highest_risk_level = score.severity
                incident_id = incident.id

            self.db.commit()
        except SQLAlchemyError as exc:
            self.db.rollback()
            raise PersistenceError('Failed to persist screening result') from exc

        return ScreeningResponse(
            incident_id=incident_id,
            escalation_required=score.severity == 'high',
            score=score,
            recommended_action=self.risk_engine.recommended_action(score.severity),
        )

    @staticmethod
    def _build_summary(message: str) -> str:
        compact = ' '.join(message.split())
        return compact[:500]
