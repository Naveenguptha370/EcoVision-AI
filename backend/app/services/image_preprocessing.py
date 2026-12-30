"""Secure image upload validation and preprocessing."""

from __future__ import annotations

import io
from dataclasses import dataclass
from typing import Tuple

from PIL import Image, ImageOps, UnidentifiedImageError

from backend.app.core.config import get_settings
from backend.app.core.exceptions import InvalidImageError


@dataclass
class PreprocessedImage:
    image: Image.Image
    width: int
    height: int
    mean_rgb: Tuple[float, float, float]
    brightness: float
    is_low_quality: bool
    quality_note: str | None


def _has_valid_signature(data: bytes) -> bool:
    if len(data) < 12:
        return False
    is_jpeg = data.startswith(b"\xff\xd8\xff")
    is_png = data.startswith(b"\x89PNG\r\n\x1a\n")
    is_webp = data[:4] == b"RIFF" and data[8:12] == b"WEBP"
    return is_jpeg or is_png or is_webp


def validate_and_preprocess(
    content: bytes,
    content_type: str | None,
    min_dim: int = 32,
) -> PreprocessedImage:
    settings = get_settings()

    if not content:
        raise InvalidImageError("Uploaded image file is empty.")

    if len(content) > settings.max_upload_bytes:
        raise InvalidImageError(
            f"Image exceeds maximum allowed size of {settings.MAX_UPLOAD_SIZE_MB} MB."
        )

    if content_type and content_type not in settings.allowed_mime_types:
        raise InvalidImageError(
            f"Unsupported image type '{content_type}'. Allowed: {', '.join(settings.allowed_mime_types)}."
        )

    if not _has_valid_signature(content):
        raise InvalidImageError("Invalid image file signature. Only JPEG, PNG, and WebP images are accepted.")

    try:
        with Image.open(io.BytesIO(content)) as raw:
            raw.load()
            img = ImageOps.exif_transpose(raw).convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise InvalidImageError("Could not decode image file. The file may be corrupted.") from exc

    width, height = img.size
    if width < min_dim or height < min_dim:
        raise InvalidImageError(f"Image dimensions ({width}x{height}) are too small. Minimum is {min_dim}x{min_dim}.")

    # Lightweight feature summary (also useful for image quality checks)
    thumb = img.resize((64, 64))
    pixels = list(thumb.getdata())
    n = max(len(pixels), 1)
    r_mean = sum(p[0] for p in pixels) / n
    g_mean = sum(p[1] for p in pixels) / n
    b_mean = sum(p[2] for p in pixels) / n
    brightness = (0.299 * r_mean + 0.587 * g_mean + 0.114 * b_mean) / 255.0

    quality_note = None
    is_low_quality = False
    if brightness < 0.12:
        is_low_quality = True
        quality_note = "Image is very dark; classification confidence may be degraded."
    elif brightness > 0.94:
        is_low_quality = True
        quality_note = "Image appears overexposed; classification confidence may be degraded."

    return PreprocessedImage(
        image=img,
        width=width,
        height=height,
        mean_rgb=(round(r_mean, 2), round(g_mean, 2), round(b_mean, 2)),
        brightness=round(brightness, 3),
        is_low_quality=is_low_quality,
        quality_note=quality_note,
    )
