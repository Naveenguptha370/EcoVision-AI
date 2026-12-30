"""Unit tests for ML training and evaluation helper utilities."""

import pytest

from ml.datasets.report import render_split_markdown
from ml.evaluation.error_analysis import top_confusion_pairs
from ml.evaluation.temperature_scaling import apply_temperature_scaling
from ml.training.config import TrainingConfig
from ml.training.early_stopping import EarlyStopping


def test_training_config_json_roundtrip(tmp_path):
    cfg = TrainingConfig(architecture="resnet18", epochs=12, seed=7)
    target = cfg.save_json(tmp_path / "cfg.json")
    loaded = TrainingConfig.load_json(target)
    assert loaded == cfg


def test_early_stopping_min_mode():
    es = EarlyStopping(patience=2, mode="min")
    assert es.step(1.0) is True
    assert es.step(1.1) is False
    assert es.should_stop is False
    assert es.step(1.2) is False
    assert es.should_stop is True


def test_top_confusion_pairs():
    cm = [[8, 2, 0], [1, 7, 3], [0, 0, 10]]
    pairs = top_confusion_pairs(cm, ["plastic", "paper", "glass"], top_k=2)
    assert pairs[0] == {"true_class": "paper", "predicted_class": "glass", "count": 3}
    assert pairs[1] == {"true_class": "plastic", "predicted_class": "paper", "count": 2}


def test_temperature_scaling_sums_to_one():
    probs = apply_temperature_scaling([2.0, 1.0, 0.0], temperature=1.5)
    assert round(sum(probs), 4) == 1.0
    with pytest.raises(ValueError):
        apply_temperature_scaling([1.0, 2.0], temperature=0.0)


def test_render_split_markdown():
    md = render_split_markdown({"train": {"plastic": 7}, "val": {"plastic": 1}, "test": {"plastic": 2}})
    assert "`plastic` | 7 | 1 | 2 | 10" in md
