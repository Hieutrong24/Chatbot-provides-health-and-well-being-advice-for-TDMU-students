from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


class AuditRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, action: str, entity_id: str | None = None, detail: str | None = None) -> AuditLog:
        item = AuditLog(action=action, entity_id=entity_id, detail=detail)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item
