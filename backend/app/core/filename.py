"""Safe upload filename sanitization utilities."""

from __future__ import annotations

import os
import re

_SAFE_CHARS_RE = re.compile(r"[^A-Za-z0-9._-]+")


def sanitize_filename(filename: str | None, default: str = "upload.jpg", max_length: int = 120) -> str:
    """Return a path-safe basename stripped of traversal tokens and special characters."""
    if not filename:
        return default
    base = os.path.basename(filename.replace("\\", "/")).strip()
    if not base or base in {".", ".."}:
        return default
    cleaned = _SAFE_CHARS_RE.sub("_", base).strip("._")
    if not cleaned:
        return default
    if len(cleaned) <= max_length:
        return cleaned
    stem, ext = os.path.splitext(cleaned)
    keep = max(1, max_length - len(ext))
    return f"{stem[:keep]}{ext}"
