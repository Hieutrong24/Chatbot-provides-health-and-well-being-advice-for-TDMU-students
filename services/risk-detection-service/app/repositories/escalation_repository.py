from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.escalation_log import EscalationLog


class EscalationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> EscalationLog:
        entity = EscalationLog(**kwargs)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def find_latest_by_incident_and_channel(self, incident_id: str, channel: str) -> EscalationLog | None:
        stmt = (
            select(EscalationLog)
            .where(EscalationLog.incident_id == incident_id)
            .where(EscalationLog.channel == channel)
            .where(EscalationLog.escalation_status == "escalated")
            .order_by(desc(EscalationLog.created_at))
            .limit(1)
        )
        return self.db.execute(stmt).scalar_one_or_none()
