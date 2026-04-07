import secrets
from dataclasses import dataclass
from datetime import timedelta

from app.adapters.jwt_adapter import create_access_token
from app.core.config import get_settings
from app.core.exceptions import AuthenticationError
from app.core.security import sha256_text, utcnow
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.schemas.token import TokenPairOut


@dataclass
class TokenBundle:
    session_id: str
    access_token: str
    refresh_token: str
    expires_at: object


class TokenService:
    def __init__(self, db):
        self.db = db
        self.repo = RefreshTokenRepository(db)
        self.settings = get_settings()

    async def issue(self, user, request, device_label: str | None = None) -> TokenPairOut:
        access_token, expires_at = create_access_token(subject={'id': str(user.id), 'email': user.email, 'role': user.role})
        refresh_token = secrets.token_urlsafe(48)
        session = await self.repo.create(
            user_id=user.id,
            token_hash=sha256_text(refresh_token),
            device_label=device_label,
            expires_at=utcnow() + timedelta(days=self.settings.refresh_token_expire_days),
            ip_hash=request and request.client and sha256_text(request.client.host) or None,
            user_agent_hash=request and request.headers.get('user-agent') and sha256_text(request.headers.get('user-agent')) or None,
            metadata_json={},
        )
        return TokenPairOut(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=self.settings.access_token_expire_minutes * 60,
            expires_at=expires_at,
            session_id=session.id,
            user=user,
        )

    async def rotate(self, refresh_token: str, request, device_label: str | None = None):
        record = await self.repo.get_by_hash(sha256_text(refresh_token))
        if record is None or record.revoked_at is not None or record.expires_at <= utcnow():
            raise AuthenticationError('Invalid or expired refresh token')
        await self.repo.revoke(record, revoked_at=utcnow())
        user = record.user if hasattr(record, 'user') else None
        return record

    async def revoke(self, user_id, refresh_token: str | None = None, session_id=None) -> None:
        if refresh_token:
            record = await self.repo.get_by_hash(sha256_text(refresh_token))
            if record is not None and str(record.user_id) == str(user_id) and record.revoked_at is None:
                await self.repo.revoke(record, revoked_at=utcnow())
            return
        if session_id:
            items = await self.repo.list_active_by_user(user_id)
            for item in items:
                if str(item.id) == str(session_id) and item.revoked_at is None:
                    await self.repo.revoke(item, revoked_at=utcnow())
                    return
        raise AuthenticationError('Session not found')
