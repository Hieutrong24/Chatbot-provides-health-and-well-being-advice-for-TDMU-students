from app.models.audit_log import AuditLog


class AuditService:
    def __init__(self, db):
        self.db = db

    def log(self, event, user_id, session_id, risk_level):
        log = AuditLog(
            action=event,
            anonymous_user_id=user_id,
            session_id=session_id,
            resource_type="chat_session",
            resource_id=session_id,
            status="success",
            details={"risk_level": risk_level},
        )
        self.db.add(log)
