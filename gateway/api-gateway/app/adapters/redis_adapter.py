from __future__ import annotations

from typing import Any

from app.core.config import get_settings

try:
    import redis.asyncio as redis
except Exception:  # pragma: no cover
    redis = None


class RedisAdapter:
    def __init__(self):
        self.settings = get_settings()
        self._client = None

    async def get_client(self):
        if not self.settings.enable_redis_rate_limit or redis is None:
            return None
        if self._client is None:
            self._client = redis.from_url(self.settings.redis_url, decode_responses=True)
        return self._client

    async def ping(self) -> bool:
        client = await self.get_client()
        if client is None:
            return False
        try:
            return bool(await client.ping())
        except Exception:
            return False

    async def get(self, key: str) -> Any:
        client = await self.get_client()
        if client is None:
            return None
        return await client.get(key)

    async def set(self, key: str, value: Any, expire_seconds: int | None = None) -> None:
        client = await self.get_client()
        if client is None:
            return
        await client.set(key, value, ex=expire_seconds)

    async def incr(self, key: str, expire_seconds: int | None = None) -> int | None:
        client = await self.get_client()
        if client is None:
            return None
        value = await client.incr(key)
        if expire_seconds:
            await client.expire(key, expire_seconds)
        return int(value)
