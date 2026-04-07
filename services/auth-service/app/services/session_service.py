from app.schemas.common import MessageOut
from app.schemas.session import SessionListOut, SessionOut
from app.services.audit_service import AuditService
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.core.security import utcnow


class SessionService:
    def __init__(self, db):
        self.db = db
        self.repo = RefreshTokenRepository(db)
        self.audit = AuditService(db)

    async def list_sessions(self, user_id) -> SessionListOut:
        items = await self.repo.list_active_by_user(user_id)
        return SessionListOut(
            items=[
                SessionOut(
                    id=item.id,
                    device_label=item.device_label,
                    issued_at=item.issued_at,
                    expires_at=item.expires_at,
                    revoked_at=item.revoked_at,
                    is_current=False,
                )
                for item in items
            ]
        )

    async def revoke_session(self, user_id, session_id, request=None) -> MessageOut:
        items = await self.repo.list_active_by_user(user_id)
        for item in items:
            if str(item.id) == str(session_id):
                if item.revoked_at is None:
                    await self.repo.revoke(item, revoked_at=utcnow())
                await self.db.commit()
                await self.audit.log(request, 'session_revoke', 'success', user_id=user_id, details={'session_id': str(session_id)})
                return MessageOut(message='Session revoked', timestamp=utcnow())
        return MessageOut(message='Session already absent', timestamp=utcnow())

    async def revoke_all_sessions(self, user_id, request=None) -> MessageOut:
        await self.repo.revoke_all(user_id, revoked_at=utcnow())
        await self.db.commit()
        await self.audit.log(request, 'session_revoke_all', 'success', user_id=user_id)
        return MessageOut(message='All sessions revoked', timestamp=utcnow())
