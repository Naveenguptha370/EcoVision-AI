"""Exact duplicate image detection across dataset splits using SHA-256."""

from __future__ import annotations

import hashlib
from collections import defaultdict
from pathlib import Path
from typing import Dict, List

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def find_exact_duplicates(root_dir: Path) -> Dict[str, List[str]]:
    seen: Dict[str, List[str]] = defaultdict(list)
    for path in sorted(root_dir.rglob("*")):
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS:
            seen[hash_file(path)].append(str(path))
    return {digest: paths for digest, paths in seen.items() if len(paths) > 1}
