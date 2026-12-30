"""Unit tests for backend pagination and image metrics utilities."""

from PIL import Image

from backend.app.core.pagination import build_pagination_meta
from backend.app.services.image_metrics import summarize_image_metrics


def test_pagination_meta_normal_and_empty():
    meta = build_pagination_meta(total=45, limit=20, offset=20)
    assert meta["current_page"] == 2
    assert meta["total_pages"] == 3
    assert meta["has_next"] is True
    assert meta["has_prev"] is True

    empty = build_pagination_meta(total=0, limit=20, offset=0)
    assert empty["total_pages"] == 0
    assert empty["has_next"] is False
    assert empty["has_prev"] is False


def test_image_metrics_detects_flat_image():
    flat = Image.new("RGB", (128, 128), color=(120, 120, 120))
    summary = summarize_image_metrics(flat)
    assert summary["width"] == 128
    assert summary["height"] == 128
    assert summary["aspect_ratio"] == 1.0
    assert summary["sharpness_score"] == 0.0
    assert summary["is_likely_blurry"] is True
