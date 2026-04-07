from sqlalchemy import text, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user_identity_link import UserIdentityLink


class UserIdentityLinkRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, user_id, anonymous_user_id) -> UserIdentityLink:
        link = UserIdentityLink(user_id=user_id, anonymous_user_id=anonymous_user_id)
        self.db.add(link)
        await self.db.flush()
        await self.db.refresh(link)
        return link

    async def get_by_user_id(self, user_id) -> UserIdentityLink | None:
        result = await self.db.execute(select(UserIdentityLink).where(UserIdentityLink.user_id == user_id))
        return result.scalar_one_or_none()

    async def ensure_user_profile_exists(self, anonymous_user_id, locale: str = 'vi-VN', channel: str = 'app') -> None:
        sql = text(
            """
            INSERT INTO user_mood.user_profiles (
                id, anonymous_user_id, profile_status, platform_last_seen, locale, metadata
            )
            VALUES (gen_random_uuid(), :anonymous_user_id, 'active', :channel, :locale, '{}'::jsonb)
            ON CONFLICT (anonymous_user_id) DO NOTHING
            """
        )
        await self.db.execute(sql, {'anonymous_user_id': anonymous_user_id, 'locale': locale, 'channel': channel})
