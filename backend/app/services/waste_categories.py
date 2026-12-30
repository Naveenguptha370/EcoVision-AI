"""Waste category metadata and explanation builder."""

from __future__ import annotations

from typing import Dict, List

from ml.categories import CATEGORY_BY_KEY, CATEGORY_KEYS, WASTE_CATEGORIES


def get_category_meta(category_key: str) -> Dict:
    return CATEGORY_BY_KEY.get(category_key, CATEGORY_BY_KEY["general_waste"])


def list_all_categories() -> List[Dict]:
    return list(WASTE_CATEGORIES)


def is_valid_category(category_key: str) -> bool:
    return category_key in CATEGORY_KEYS


def build_explanation(category_key: str, confidence: float, is_uncertain: bool, model_loaded: bool) -> str:
    meta = get_category_meta(category_key)
    pct = round(confidence * 100, 1)
    base = (
        f"Predicted material: {meta['display_name']} ({pct}% confidence). "
        f"Recyclability classification: {meta['recyclability'].replace('_', ' ')}. "
    )
    if not model_loaded:
        base += (
            "Notice: No trained PyTorch checkpoint is currently loaded at MODEL_PATH; "
            "this result comes from the lightweight image-feature baseline and must be treated as unverified demo output. "
        )
    if is_uncertain:
        base += (
            "Uncertainty warning: Please visually inspect this item for food residue, mixed materials, "
            "or local recycling rules before placing it in a recycling bin."
        )
    else:
        base += meta["contamination_note"]
    return base
