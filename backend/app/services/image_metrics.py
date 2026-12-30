"""Lightweight image geometry and sharpness metrics."""

from __future__ import annotations

from typing import Dict

import numpy as np
from PIL import Image


def compute_sharpness_score(image: Image.Image) -> float:
    """Estimate focus sharpness using a discrete Laplacian variance on grayscale pixels."""
    gray = np.asarray(image.convert("L").resize((128, 128)), dtype=np.float32)
    laplacian = (
        -4.0 * gray[1:-1, 1:-1]
        + gray[:-2, 1:-1]
        + gray[2:, 1:-1]
        + gray[1:-1, :-2]
        + gray[1:-1, 2:]
    )
    return round(float(np.var(laplacian)), 2)


def summarize_image_metrics(image: Image.Image, blur_threshold: float = 40.0) -> Dict[str, object]:
    width, height = image.size
    aspect_ratio = round(width / max(height, 1), 3)
    sharpness = compute_sharpness_score(image)
    return {
        "width": width,
        "height": height,
        "aspect_ratio": aspect_ratio,
        "sharpness_score": sharpness,
        "is_likely_blurry": sharpness < blur_threshold,
    }
