from uuid import UUID

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email_normalized: str) -> User | None:
        stmt: Select = select(User).where(User.email_normalized == email_normalized)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_id(self, user_id: UUID) -> User | None:
        stmt = select(User).where(User.id == user_id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def create(self, **kwargs) -> User:
        kwargs.pop("email_normalized", None)
        user = User(**kwargs)
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def update(self, user: User, **kwargs) -> User:
        kwargs.pop("email_normalized", None)
        for key, value in kwargs.items():
            setattr(user, key, value)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def list_users(self, status: str | None = None, limit: int = 20) -> list[User]:
        stmt = select(User).order_by(User.created_at.desc()).limit(limit)
        if status:
            stmt = stmt.where(User.account_status == status)
        result = await self.db.execute(stmt)
        return list(result.scalars())