"""Serializable training experiment configuration."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class TrainingConfig:
    architecture: str = "mobilenet_v2"
    image_size: int = 224
    batch_size: int = 32
    epochs: int = 20
    learning_rate: float = 3e-4
    weight_decay: float = 1e-4
    label_smoothing: float = 0.05
    patience: int = 5
    seed: int = 42
    train_ratio: float = 0.70
    val_ratio: float = 0.15

    def to_dict(self) -> dict:
        return asdict(self)

    def save_json(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")
        return path

    @classmethod
    def load_json(cls, path: Path) -> "TrainingConfig":
        payload = json.loads(path.read_text(encoding="utf-8"))
        return cls(**payload)
