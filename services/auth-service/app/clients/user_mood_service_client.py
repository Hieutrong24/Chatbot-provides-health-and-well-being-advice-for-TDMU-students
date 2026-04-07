import httpx

from app.core.config import get_settings
from app.core.exceptions import DownstreamServiceError


class UserMoodServiceClient:
    def __init__(self):
        settings = get_settings()
        self.base_url = settings.user_mood_service_base_url.rstrip('/')

    async def bootstrap_profile(self, anonymous_user_id: str, locale: str, channel: str) -> dict:
        payload = {
            'anonymous_user_id': anonymous_user_id,
            'locale': locale,
            'channel': channel,
        }
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(f'{self.base_url}/api/v1/profiles/bootstrap', json=payload)
        if response.status_code >= 400:
            raise DownstreamServiceError('Unable to bootstrap user profile in user-mood-service')
        return response.json()
