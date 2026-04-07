from datetime import timedelta

from app.core.config import get_settings
from app.core.exceptions import PolicyViolationError
from app.core.security import utcnow


async def ensure_login_not_locked(repo, email_normalized: str) -> None:
    settings = get_settings()
    since = utcnow() - timedelta(minutes=settings.failed_login_lock_minutes)
    failures = await repo.count_recent_failures(email_normalized, since)
    if failures >= settings.max_failed_login_attempts:
        raise PolicyViolationError('Too many failed login attempts. Please try again later.')
