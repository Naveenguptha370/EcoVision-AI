"""Post-hoc temperature scaling helper for probability calibration."""

from __future__ import annotations

from typing import Sequence

import numpy as np


def apply_temperature_scaling(logits: Sequence[float], temperature: float = 1.0) -> list[float]:
    """Apply temperature scaling and return numerically stable softmax probabilities."""
    if temperature <= 0:
        raise ValueError("temperature must be strictly positive")
    arr = np.asarray(logits, dtype=np.float64) / float(temperature)
    shifted = arr - np.max(arr)
    exps = np.exp(shifted)
    probs = exps / np.sum(exps)
    return [round(float(p), 6) for p in probs]
