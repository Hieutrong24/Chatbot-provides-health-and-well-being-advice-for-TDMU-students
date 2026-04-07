from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.exceptions import BusinessRuleError, NotFoundError, PersistenceError
from app.repositories.escalation_repository import EscalationRepository
from app.repositories.incident_repository import IncidentRepository


class EscalationService:
    def __init__(
        self,
        db: Session,
        incident_repository: IncidentRepository,
        escalation_repository: EscalationRepository,
    ) -> None:
        self.db = db
        self.incident_repository = incident_repository
        self.escalation_repository = escalation_repository

    def escalate(self, incident_id: str, channel: str, note: str) -> dict:
        incident = self.incident_repository.get(incident_id)
        if incident is None:
            raise NotFoundError('Incident not found')

        normalized_channel = channel.strip().lower()
        if normalized_channel not in settings.escalation_channels:
            raise BusinessRuleError('Unsupported escalation channel')

        if incident.highest_risk_level != 'high':
            raise BusinessRuleError('Only high-risk incidents can be escalated')

        normalized_note = note.strip()
        if not normalized_note:
            raise BusinessRuleError('Escalation note must not be blank')

        existing_log = self.escalation_repository.find_latest_by_incident_and_channel(
            incident_id=incident_id,
            channel=normalized_channel,
        )
        if existing_log is not None:
            if incident.incident_status != 'escalated':
                try:
                    self.incident_repository.update_status(incident, 'escalated')
                    self.db.commit()
                except SQLAlchemyError as exc:
                    self.db.rollback()
                    raise PersistenceError('Failed to update escalation status') from exc
            return {
                'incident_id': incident_id,
                'action': 'escalated',
                'channel': normalized_channel,
                'note': existing_log.note,
            }

        try:
            self.escalation_repository.create(
                incident_id=incident_id,
                channel=normalized_channel,
                destination_code='tdmu_support',
                action='escalated',
                note=normalized_note,
            )
            self.incident_repository.update_status(incident, 'escalated')
            self.db.commit()
        except SQLAlchemyError as exc:
            self.db.rollback()
            raise PersistenceError('Failed to persist escalation') from exc

        return {
            'incident_id': incident_id,
            'action': 'escalated',
            'channel': normalized_channel,
            'note': normalized_note,
        }
