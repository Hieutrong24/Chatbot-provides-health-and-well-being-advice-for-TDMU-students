from __future__ import annotations

import time
from typing import Any

from app.adapters.redis_adapter import RedisAdapter


class CacheAdapter:
    def __init__(self):
        self.redis = RedisAdapter()
        self._memory: dict[str, tuple[Any, float | None]] = {}

    async def get(self, key: str) -> Any:
        redis_value = await self.redis.get(key)
        if redis_value is not None:
            return redis_value
        item = self._memory.get(key)
        if item is None:
            return None
        value, expires_at = item
        if expires_at and expires_at <= time.time():
            self._memory.pop(key, None)
            return None
        return value

    async def set(self, key: str, value: Any, ttl: int | None = None) -> None:
        if await self.redis.ping():
            await self.redis.set(key, value, expire_seconds=ttl)
            return
        expires_at = time.time() + ttl if ttl else None
        self._memory[key] = (value, expires_at)

    async def incr(self, key: str, ttl: int | None = None) -> int:
        redis_value = await self.redis.incr(key, expire_seconds=ttl)
        if redis_value is not None:
            return int(redis_value)

        current = await self.get(key)
        new_value = int(current or 0) + 1
        await self.set(key, new_value, ttl=ttl)
        return new_value
