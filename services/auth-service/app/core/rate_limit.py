from app.adapters.cache_adapter import cache_adapter
from app.core.config import get_settings
from app.core.exceptions import PolicyViolationError


async def check_rate_limit(key: str) -> None:
    settings = get_settings()
    current = await cache_adapter.increment(key, ttl_seconds=settings.rate_limit_window_seconds)
    if current > settings.rate_limit_per_minute:
        raise PolicyViolationError('Rate limit exceeded')
