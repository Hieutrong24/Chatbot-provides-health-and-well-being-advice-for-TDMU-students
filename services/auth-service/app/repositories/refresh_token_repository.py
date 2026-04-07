from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.refresh_token import RefreshToken


class RefreshTokenRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, **kwargs) -> RefreshToken:
        item = RefreshToken(**kwargs)
        self.db.add(item)
        await self.db.flush()
        await self.db.refresh(item)
        return item

    async def get_by_hash(self, token_hash: str) -> RefreshToken | None:
        result = await self.db.execute(select(RefreshToken).where(RefreshToken.token_hash == token_hash))
        return result.scalar_one_or_none()

    async def list_active_by_user(self, user_id) -> list[RefreshToken]:
        stmt = select(RefreshToken).order_by(RefreshToken.issued_at.desc())
        if user_id is not None:
            stmt = stmt.where(RefreshToken.user_id == user_id)
        result = await self.db.execute(stmt)
        return list(result.scalars())

    async def revoke(self, item: RefreshToken, revoked_at, replaced_by_token_id=None) -> RefreshToken:
        item.revoked_at = revoked_at
        item.replaced_by_token_id = replaced_by_token_id
        await self.db.flush()
        await self.db.refresh(item)
        return item

    async def revoke_all(self, user_id, revoked_at) -> None:
        for item in await self.list_active_by_user(user_id):
            if item.revoked_at is None:
                item.revoked_at = revoked_at
        await self.db.flush()
