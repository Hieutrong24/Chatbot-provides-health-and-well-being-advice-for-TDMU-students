from app.core.security import utcnow
from app.repositories.refresh_token_repository import RefreshTokenRepository


async def cleanup_expired_tokens(db) -> int:
    repo = RefreshTokenRepository(db)
    count = 0
    for item in await repo.list_active_by_user(None):
        if item.expires_at <= utcnow() and item.revoked_at is None:
            item.revoked_at = utcnow()
            count += 1
    if count:
        await db.commit()
    return count
