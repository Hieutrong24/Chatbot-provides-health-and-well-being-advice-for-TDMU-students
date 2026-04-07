class AuditService:
    def record(self, event: str) -> dict:
        return {"event": event, "status": "recorded"}
