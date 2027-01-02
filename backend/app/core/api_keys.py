"""Hashed API key utilities for smart-bin and IoT integrations."""

from __future__ import annotations

import hashlib
import hmac
import secrets
from typing import Tuple


def generate_api_key(prefix: str = "eco") -> Tuple[str, str]:
    """Return `(plaintext_key, sha256_hex_digest)`. Store only the digest."""
    raw = f"{prefix}_{secrets.token_urlsafe(32)}"
    digest = hash_api_key(raw)
    return raw, digest


def hash_api_key(plaintext_key: str) -> str:
    return hashlib.sha256(plaintext_key.encode("utf-8")).hexdigest()


def verify_api_key(plaintext_key: str, expected_digest: str) -> bool:
    return hmac.compare_digest(hash_api_key(plaintext_key), expected_digest)
