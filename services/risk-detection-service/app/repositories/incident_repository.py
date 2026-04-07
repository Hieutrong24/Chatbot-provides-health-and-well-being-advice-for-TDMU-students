from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.models.risk_incident import RiskIncident


class IncidentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **kwargs) -> RiskIncident:
        entity = RiskIncident(**kwargs)
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def get(self, incident_id: str) -> RiskIncident | None:
        return self.db.get(RiskIncident, incident_id)

    def find_latest_active(self, session_id: str, severity: str, summary: str) -> RiskIncident | None:
        stmt = (
            select(RiskIncident)
            .where(RiskIncident.session_id == session_id)
            .where(RiskIncident.highest_risk_level == severity)
            .where(RiskIncident.resolution_note == summary)
            .where(RiskIncident.incident_status.in_(["open", "escalated"]))
            .order_by(desc(RiskIncident.created_at))
            .limit(1)
        )
        return self.db.execute(stmt).scalar_one_or_none()

    def update_status(self, incident: RiskIncident, status: str) -> RiskIncident:
        incident.incident_status = status
        self.db.add(incident)
        self.db.flush()
        self.db.refresh(incident)
        return incident
