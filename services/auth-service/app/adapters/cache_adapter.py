import time

from app.adapters.redis_adapter import redis_adapter


class CacheAdapter:
    def __init__(self):
        self._store: dict[str, tuple[int, float]] = {}

    async def increment(self, key: str, ttl_seconds: int) -> int:
        redis_value = await redis_adapter.increment(key, ttl_seconds)
        if redis_value is not None:
            return redis_value
        now = time.time()
        value, expires_at = self._store.get(key, (0, now + ttl_seconds))
        if expires_at <= now:
            value, expires_at = 0, now + ttl_seconds
        value += 1
        self._store[key] = (value, expires_at)
        return value


cache_adapter = CacheAdapter()
