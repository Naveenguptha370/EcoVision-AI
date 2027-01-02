"""Dataset class imbalance analyzer."""

from __future__ import annotations

from typing import Dict, List


def analyze_class_balance(class_counts: Dict[str, int], warn_ratio: float = 3.0) -> Dict[str, object]:
    non_zero = [v for v in class_counts.values() if v > 0]
    if not non_zero:
        return {"imbalance_ratio": 0.0, "is_imbalanced": True, "missing_classes": list(class_counts.keys())}

    max_count = max(non_zero)
    min_count = min(non_zero)
    ratio = round(max_count / min_count, 2)
    missing: List[str] = [k for k, v in class_counts.items() if v == 0]
    return {
        "max_count": max_count,
        "min_count": min_count,
        "imbalance_ratio": ratio,
        "is_imbalanced": ratio >= warn_ratio or len(missing) > 0,
        "missing_classes": missing,
    }
