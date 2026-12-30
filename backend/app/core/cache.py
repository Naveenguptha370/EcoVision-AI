"""Optional Redis cache with thread-safe in-memory TTL fallback."""

from __future__ import annotations

import json
import os
import threading
import time
from typing import Any, Optional


class TTLCache:
    def __init__(self, default_ttl_seconds: float = 60.0) -> None:
        self.default_ttl = default_ttl_seconds
        self._store: dict[str, tuple[float, Any]] = {}
        self._lock = threading.Lock()
        self._redis = self._try_connect_redis()

    def _try_connect_redis(self):
        url = os.getenv("REDIS_URL", "").strip()
        if not url:
            return None
        try:
            import redis  # type: ignore

            return redis.from_url(url, decode_responses=True)
        except Exception:
            return None

    def get(self, key: str) -> Optional[Any]:
        if self._redis is not None:
            try:
                raw = self._redis.get(key)
                return json.loads(raw) if raw is not None else None
            except Exception:
                pass
        now = time.monotonic()
        with self._lock:
            item = self._store.get(key)
            if item is None:
                return None
            expires_at, value = item
            if now >= expires_at:
                del self._store[key]
                return None
            return value

    def set(self, key: str, value: Any, ttl_seconds: Optional[float] = None) -> None:
        ttl = int(self.default_ttl if ttl_seconds is None else ttl_seconds)
        if self._redis is not None:
            try:
                self._redis.setex(key, ttl, json.dumps(value))
                return
            except Exception:
                pass
        with self._lock:
            self._store[key] = (time.monotonic() + ttl, value)

    def invalidate(self, prefix: str = "") -> int:
        with self._lock:
            if not prefix:
                n = len(self._store)
                self._store.clear()
                return n
            keys = [k for k in self._store if k.startswith(prefix)]
            for k in keys:
                del self._store[k]
            return len(keys)


_cache_instance: TTLCache | None = None


def get_cache() -> TTLCache:
    global _cache_instance
    if _cache_instance is None:
        _cache_instance = TTLCache()
    return _cache_instance
