"""Deterministic image perturbation helpers for robustness evaluation."""

from __future__ import annotations

from PIL import Image, ImageEnhance


def adjust_lighting(image: Image.Image, brightness: float = 1.0, contrast: float = 1.0) -> Image.Image:
    out = ImageEnhance.Brightness(image.convert("RGB")).enhance(brightness)
    out = ImageEnhance.Contrast(out).enhance(contrast)
    return out
