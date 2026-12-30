"""Simple in-memory sliding-window rate limiter middleware."""

from __future__ import annotations

from collections import defaultdict, deque
import time

from fastapi import Request, status
from fastapi.responses import JSONResponse


class SlidingWindowRateLimiter:
    def __init__(self, max_requests: int = 60, window_seconds: int = 60) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, client_key: str) -> bool:
        now = time.monotonic()
        cutoff = now - self.window_seconds
        bucket = self._hits[client_key]
        while bucket and bucket[0] < cutoff:
            bucket.popleft()
        if len(bucket) >= self.max_requests:
            return False
        bucket.append(now)
        return True

    async def __call__(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        if not self.allow(client_ip):
            return JSONResponse(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                content={"error": {"code": "rate_limited", "message": "Too many requests. Please slow down."}},
            )
        return await call_next(request)
