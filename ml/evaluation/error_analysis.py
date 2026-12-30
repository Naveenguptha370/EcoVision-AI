"""Identify top misclassified class pairs from a confusion matrix."""

from __future__ import annotations

from typing import Dict, List, Sequence


def top_confusion_pairs(
    confusion_matrix: Sequence[Sequence[int]],
    class_names: Sequence[str],
    top_k: int = 5,
) -> List[Dict[str, object]]:
    pairs: List[Dict[str, object]] = []
    n = len(class_names)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            count = int(confusion_matrix[i][j])
            if count > 0:
                pairs.append(
                    {
                        "true_class": class_names[i],
                        "predicted_class": class_names[j],
                        "count": count,
                    }
                )
    pairs.sort(key=lambda item: int(item["count"]), reverse=True)
    return pairs[:top_k]
