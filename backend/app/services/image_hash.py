"""Difference hash (dHash) helper for near-duplicate image detection."""

from __future__ import annotations

import numpy as np
from PIL import Image


def compute_dhash(image: Image.Image, hash_size: int = 8) -> str:
    gray = np.asarray(
        image.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS),
        dtype=np.int16,
    )
    diff = gray[:, 1:] > gray[:, :-1]
    bits = "".join("1" if b else "0" for b in diff.flatten())
    return f"{int(bits, 2):0{hash_size * hash_size // 4}x}"


def hamming_distance_hex(h1: str, h2: str) -> int:
    if len(h1) != len(h2):
        raise ValueError("Hashes must have equal length")
    x = int(h1, 16) ^ int(h2, 16)
    return x.bit_count()
