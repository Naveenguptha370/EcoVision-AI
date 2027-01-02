"""MixUp interpolation utility for classification regularization."""

from __future__ import annotations

from typing import Tuple

import numpy as np


def mixup_pair(x1: np.ndarray, y1_onehot: np.ndarray, x2: np.ndarray, y2_onehot: np.ndarray, lam: float) -> Tuple[np.ndarray, np.ndarray]:
    if not 0.0 <= lam <= 1.0:
        raise ValueError("lam must be in [0, 1]")
    x_mix = lam * x1 + (1.0 - lam) * x2
    y_mix = lam * y1_onehot + (1.0 - lam) * y2_onehot
    return x_mix, y_mix
