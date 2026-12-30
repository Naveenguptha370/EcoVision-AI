"""Lightweight rolling confidence drift indicator."""

from __future__ import annotations

from typing import Dict, Sequence


def evaluate_confidence_drift(
    baseline_confidences: Sequence[float],
    recent_confidences: Sequence[float],
    drop_threshold: float = 0.12,
) -> Dict[str, object]:
    if not baseline_confidences or not recent_confidences:
        return {
            "status": "insufficient_data",
            "baseline_mean": 0.0,
            "recent_mean": 0.0,
            "delta": 0.0,
            "drift_alert": False,
        }

    base_mean = sum(baseline_confidences) / len(baseline_confidences)
    recent_mean = sum(recent_confidences) / len(recent_confidences)
    delta = recent_mean - base_mean
    alert = delta <= -abs(drop_threshold)
    return {
        "status": "alert" if alert else "stable",
        "baseline_mean": round(base_mean, 4),
        "recent_mean": round(recent_mean, 4),
        "delta": round(delta, 4),
        "drift_alert": alert,
    }
