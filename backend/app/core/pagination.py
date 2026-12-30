"""Pagination metadata calculation helpers."""

from __future__ import annotations

import math
from typing import Dict


def build_pagination_meta(total: int, limit: int, offset: int) -> Dict[str, object]:
    safe_total = max(total, 0)
    safe_limit = max(limit, 1)
    safe_offset = max(offset, 0)
    total_pages = max(1, math.ceil(safe_total / safe_limit)) if safe_total else 0
    current_page = (safe_offset // safe_limit) + 1 if safe_total else 1
    return {
        "total": safe_total,
        "limit": safe_limit,
        "offset": safe_offset,
        "current_page": current_page,
        "total_pages": total_pages,
        "has_next": (safe_offset + safe_limit) < safe_total,
        "has_prev": safe_offset > 0,
    }
