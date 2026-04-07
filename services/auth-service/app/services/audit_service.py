from uuid import UUID

from app.repositories.auth_audit_repository import AuthAuditRepository
from app.utils.ip_utils import hash_request_ip, hash_user_agent


class AuditService:
    def __init__(self, db):
        self.repo = AuthAuditRepository(db)

    async def log(self, request, event_type: str, event_status: str, user_id=None, anonymous_user_id=None, details=None):
        request_id = getattr(request.state, 'request_id', None) if request is not None else None
        parsed_request_id = None
        if request_id:
            try:
                parsed_request_id = UUID(str(request_id))
            except ValueError:
                parsed_request_id = None
        await self.repo.create(
            user_id=user_id,
            anonymous_user_id=anonymous_user_id,
            event_type=event_type,
            event_status=event_status,
            request_id=parsed_request_id,
            ip_hash=hash_request_ip(request),
            user_agent_hash=hash_user_agent(request),
            details=details or {},
        )
