"""Confidence calibration metrics (Expected Calibration Error)."""

from __future__ import annotations

from typing import Sequence

import numpy as np


def expected_calibration_error(
    confidences: Sequence[float],
    accuracies: Sequence[int],
    n_bins: int = 10,
) -> float:
    """Compute binned Expected Calibration Error (ECE) in [0, 1]."""
    conf = np.asarray(confidences, dtype=np.float64)
    acc = np.asarray(accuracies, dtype=np.float64)
    if conf.size == 0 or conf.size != acc.size:
        raise ValueError("confidences and accuracies must be non-empty and equal length")

    bin_edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    total = float(conf.size)
    for i in range(n_bins):
        low, high = bin_edges[i], bin_edges[i + 1]
        if i == n_bins - 1:
            mask = (conf >= low) & (conf <= high)
        else:
            mask = (conf >= low) & (conf < high)
        count = float(np.sum(mask))
        if count > 0:
            avg_conf = float(np.mean(conf[mask]))
            avg_acc = float(np.mean(acc[mask]))
            ece += (count / total) * abs(avg_acc - avg_conf)
    return round(ece, 5)
