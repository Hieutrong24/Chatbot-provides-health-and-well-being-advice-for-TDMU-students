from sqlalchemy.ext.asyncio import AsyncSession

from app.models.auth_audit_log import AuthAuditLog


class AuthAuditRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, **kwargs) -> AuthAuditLog:
        item = AuthAuditLog(**kwargs)
        self.db.add(item)
        await self.db.flush()
        await self.db.refresh(item)
        return item
