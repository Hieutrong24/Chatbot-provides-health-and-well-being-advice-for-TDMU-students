from app.db.session import SessionLocal
from app.services.retention_service import RetentionService


def run() -> int:
    db = SessionLocal()
    try:
        return RetentionService(db).purge_old_sessions()
    finally:
        db.close()
