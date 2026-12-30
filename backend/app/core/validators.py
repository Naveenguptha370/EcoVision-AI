"""Input and password security validators."""

from __future__ import annotations

import re
from typing import List


def validate_password_strength(password: str, min_length: int = 8) -> List[str]:
    """Return a list of password policy violation messages (empty list means valid)."""
    errors: List[str] = []
    if len(password) < min_length:
        errors.append(f"Password must be at least {min_length} characters long.")
    if not re.search(r"[A-Z]", password):
        errors.append("Password must include at least one uppercase letter.")
    if not re.search(r"[a-z]", password):
        errors.append("Password must include at least one lowercase letter.")
    if not re.search(r"\d", password):
        errors.append("Password must include at least one digit.")
    if not re.search(r"[^A-Za-z0-9]", password):
        errors.append("Password must include at least one special character.")
    return errors


def is_strong_password(password: str, min_length: int = 8) -> bool:
    """Return True if the password satisfies all complexity requirements."""
    return len(validate_password_strength(password, min_length=min_length)) == 0
