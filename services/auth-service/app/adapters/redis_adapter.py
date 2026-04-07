try:
    import redis.asyncio as redis
except Exception:
    redis = None

from app.core.config import get_settings


class RedisAdapter:
    def __init__(self):
        self.settings = get_settings()
        self._client = redis.from_url(self.settings.redis_url) if redis and self.settings.enable_redis_cache else None

    async def increment(self, key: str, ttl_seconds: int) -> int | None:
        if self._client is None:
            return None
        value = await self._client.incr(key)
        if value == 1:
            await self._client.expire(key, ttl_seconds)
        return int(value)


redis_adapter = RedisAdapter()
