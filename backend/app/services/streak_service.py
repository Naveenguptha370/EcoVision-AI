"""Compute consecutive-day activity streaks from stored timestamps."""

from __future__ import annotations

from datetime import date, timedelta
from typing import Iterable


def compute_active_streak(dates: Iterable[date], today: date | None = None) -> dict[str, int]:
    unique_days = sorted(set(dates))
    if not unique_days:
        return {"current_streak": 0, "longest_streak": 0, "active_days": 0}

    longest = 1
    run = 1
    for i in range(1, len(unique_days)):
        if unique_days[i] == unique_days[i - 1] + timedelta(days=1):
            run += 1
            longest = max(longest, run)
        else:
            run = 1

    ref = today or unique_days[-1]
    current = 0
    cursor = ref if ref in unique_days else (ref - timedelta(days=1))
    day_set = set(unique_days)
    while cursor in day_set:
        current += 1
        cursor -= timedelta(days=1)

    return {
        "current_streak": current,
        "longest_streak": longest,
        "active_days": len(unique_days),
    }
