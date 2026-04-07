from __future__ import annotations

import time

from app.adapters.cache_adapter import CacheAdapter


class HybridRateLimiter:
    def __init__(self):
        self.cache = CacheAdapter()

    async def hit(self, key: str, limit: int, window_seconds: int) -> tuple[bool, int, int]:
        now = int(time.time())
        window_key = f"{key}:{now // window_seconds}"
        count = await self.cache.incr(window_key, ttl=window_seconds)
        retry_after = window_seconds - (now % window_seconds)
        allowed = count <= limit
        return allowed, count, retry_after
