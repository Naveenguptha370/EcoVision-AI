"""Loss functions and class-weighting utilities for imbalanced waste datasets."""

from __future__ import annotations

from typing import Sequence


def compute_class_weights(class_counts: Sequence[int]) -> list[float]:
    """Compute inverse-frequency normalized weights for CrossEntropyLoss."""
    total = sum(class_counts)
    num_classes = len(class_counts)
    if total == 0 or num_classes == 0:
        return [1.0] * max(num_classes, 1)
    weights = []
    for count in class_counts:
        if count <= 0:
            weights.append(0.0)
        else:
            weights.append(total / (num_classes * count))
    return weights


def build_criterion(class_counts: Sequence[int] | None = None, label_smoothing: float = 0.05):
    """Build CrossEntropyLoss with optional class weights and label smoothing."""
    import torch
    import torch.nn as nn

    if class_counts is not None:
        weights = torch.tensor(compute_class_weights(class_counts), dtype=torch.float32)
        return nn.CrossEntropyLoss(weight=weights, label_smoothing=label_smoothing)
    return nn.CrossEntropyLoss(label_smoothing=label_smoothing)
