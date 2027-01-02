"""Deterministic stratified K-fold splitter for small waste datasets."""

from __future__ import annotations

import random
from typing import Dict, List, Sequence, Tuple


def make_stratified_folds(
    grouped: Dict[str, Sequence[str]],
    k: int = 5,
    seed: int = 42,
) -> List[Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]]:
    if k < 2:
        raise ValueError("k must be >= 2")
    rng = random.Random(seed)
    folds: List[List[Tuple[str, str]]] = [[] for _ in range(k)]
    for label, paths in sorted(grouped.items()):
        items = list(paths)
        rng.shuffle(items)
        for idx, path in enumerate(items):
            folds[idx % k].append((path, label))

    splits: List[Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]] = []
    for i in range(k):
        val_set = folds[i]
        train_set = [pair for j, fold in enumerate(folds) if j != i for pair in fold]
        splits.append((train_set, val_set))
    return splits
