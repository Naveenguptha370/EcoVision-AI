"""Reusable early stopping monitor for model training."""

from __future__ import annotations


class EarlyStopping:
    def __init__(self, patience: int = 5, min_delta: float = 0.0, mode: str = "min") -> None:
        if patience < 1:
            raise ValueError("patience must be >= 1")
        if mode not in {"min", "max"}:
            raise ValueError("mode must be 'min' or 'max'")
        self.patience = patience
        self.min_delta = min_delta
        self.mode = mode
        self.best_score: float | None = None
        self.counter = 0
        self.should_stop = False

    def step(self, score: float) -> bool:
        """Update tracker with latest metric and return True if it improved."""
        if self.best_score is None:
            self.best_score = score
            self.counter = 0
            return True

        improved = (
            score < (self.best_score - self.min_delta)
            if self.mode == "min"
            else score > (self.best_score + self.min_delta)
        )
        if improved:
            self.best_score = score
            self.counter = 0
            return True

        self.counter += 1
        if self.counter >= self.patience:
            self.should_stop = True
        return False
