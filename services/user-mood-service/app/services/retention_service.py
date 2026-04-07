from datetime import timedelta

from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.anonymized_session import AnonymizedSession
from app.utils.date_utils import utcnow


class RetentionService:
    def __init__(self, db: Session):
        self.db = db

    def purge_old_sessions(self) -> int:
        cutoff = utcnow() - timedelta(days=settings.retention_days)
        stmt = delete(AnonymizedSession).where(AnonymizedSession.created_at < cutoff)
        result = self.db.execute(stmt)
        self.db.commit()
        return result.rowcount or 0