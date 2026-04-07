from uuid import uuid4

from app.clients.user_mood_service_client import UserMoodServiceClient
from app.core.config import get_settings
from app.repositories.user_identity_link_repository import UserIdentityLinkRepository


class IdentityLinkService:
    def __init__(self, db):
        self.db = db
        self.repo = UserIdentityLinkRepository(db)
        self.settings = get_settings()

    async def ensure_identity_link(self, user_id, locale: str = 'vi-VN', channel: str = 'app'):
        existing = await self.repo.get_by_user_id(user_id)
        if existing is not None:
            return existing

        anonymous_user_id = uuid4()
        if self.settings.enable_user_mood_bootstrap:
            client = UserMoodServiceClient()
            await client.bootstrap_profile(anonymous_user_id=str(anonymous_user_id), locale=locale, channel=channel)
        elif self.settings.create_profile_via_db_fallback:
            await self.repo.ensure_user_profile_exists(anonymous_user_id, locale=locale, channel=channel)

        return await self.repo.create(user_id=user_id, anonymous_user_id=anonymous_user_id)
