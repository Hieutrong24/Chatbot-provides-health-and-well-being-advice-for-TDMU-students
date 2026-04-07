import pytest

from app.core.rate_limit import HybridRateLimiter


@pytest.mark.asyncio
async def test_rate_limit_memory_fallback():
    limiter = HybridRateLimiter()
    allowed, count, _ = await limiter.hit("ip:127.0.0.1", limit=2, window_seconds=60)
    assert allowed is True
    assert count == 1

    allowed, count, _ = await limiter.hit("ip:127.0.0.1", limit=2, window_seconds=60)
    assert allowed is True
    assert count == 2

    allowed, count, _ = await limiter.hit("ip:127.0.0.1", limit=2, window_seconds=60)
    assert allowed is False
    assert count == 3
