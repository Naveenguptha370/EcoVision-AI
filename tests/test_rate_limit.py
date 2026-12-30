"""Unit tests for sliding-window rate limiter."""

from backend.app.core.rate_limit import SlidingWindowRateLimiter


def test_rate_limiter_blocks_over_threshold():
    limiter = SlidingWindowRateLimiter(max_requests=2, window_seconds=60)
    assert limiter.allow("127.0.0.1") is True
    assert limiter.allow("127.0.0.1") is True
    assert limiter.allow("127.0.0.1") is False
    # Different IP remains allowed
    assert limiter.allow("10.0.0.1") is True
