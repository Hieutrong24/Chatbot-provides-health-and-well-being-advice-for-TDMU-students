from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.email_verification_token import EmailVerificationToken


class EmailVerificationRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, **kwargs) -> EmailVerificationToken:
        item = EmailVerificationToken(**kwargs)
        self.db.add(item)
        await self.db.flush()
        await self.db.refresh(item)
        return item

    async def get_by_hash(self, token_hash: str) -> EmailVerificationToken | None:
        result = await self.db.execute(select(EmailVerificationToken).where(EmailVerificationToken.token_hash == token_hash))
        return result.scalar_one_or_none()
