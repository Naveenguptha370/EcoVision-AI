"""Unit tests for EcoVision AI machine learning utilities."""

from pathlib import Path

from ml.categories import CATEGORY_KEYS, NUM_CLASSES
from ml.datasets.organize_dataset import stratified_split
from ml.evaluation.evaluate import compute_metrics
from ml.training.losses import compute_class_weights


def test_canonical_categories_count():
    assert NUM_CLASSES == 10
    assert len(set(CATEGORY_KEYS)) == 10


def test_stratified_split_preserves_counts():
    grouped = {
        "plastic": [Path(f"p{i}.jpg") for i in range(10)],
        "paper": [Path(f"pa{i}.jpg") for i in range(10)],
    }
    train, val, test = stratified_split(grouped, train_ratio=0.7, val_ratio=0.1, seed=42)
    assert len(train["plastic"]) == 7
    assert len(val["plastic"]) == 1
    assert len(test["plastic"]) == 2
    assert len(train["paper"]) + len(val["paper"]) + len(test["paper"]) == 10


def test_compute_class_weights():
    weights = compute_class_weights([10, 100])
    assert weights[0] > weights[1]
    assert round(weights[0], 2) == 5.5


def test_compute_metrics():
    report = compute_metrics([0, 0, 1, 1], [0, 1, 1, 1], ["plastic", "paper"])
    assert report["accuracy"] == 0.75
    assert report["num_samples"] == 4
    assert report["confusion_matrix"] == [[1, 1], [0, 2]]
