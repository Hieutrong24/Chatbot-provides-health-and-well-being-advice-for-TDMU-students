from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.login_attempt import LoginAttempt


class LoginAttemptRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, **kwargs) -> LoginAttempt:
        item = LoginAttempt(**kwargs)
        self.db.add(item)
        await self.db.flush()
        await self.db.refresh(item)
        return item

    async def count_recent_failures(self, email_normalized: str, since: datetime) -> int:
        stmt = select(func.count(LoginAttempt.id)).where(
            LoginAttempt.email_normalized == email_normalized,
            LoginAttempt.attempted_at >= since,
            LoginAttempt.was_successful.is_(False),
        )
        result = await self.db.execute(stmt)
        return int(result.scalar_one() or 0)
