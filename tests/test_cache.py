"""Unit tests for TTL cache fallback behavior."""

from backend.app.core.cache import TTLCache


def test_ttl_cache_set_get_and_invalidate():
    cache = TTLCache(default_ttl_seconds=30)
    cache.set("education:rules:all", [{"id": 1}])
    assert cache.get("education:rules:all") == [{"id": 1}]
    assert cache.invalidate("education:") == 1
    assert cache.get("education:rules:all") is None
