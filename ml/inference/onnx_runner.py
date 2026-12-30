"""Optional ONNX Runtime CPU inference wrapper."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List, Tuple

import numpy as np


class OnnxWasteRunner:
    def __init__(self, model_path: Path) -> None:
        import onnxruntime as ort  # type: ignore

        self.model_path = Path(model_path)
        meta_path = self.model_path.with_suffix(".meta.json")
        self.meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        self.classes: List[str] = self.meta.get("classes", [])
        self.session = ort.InferenceSession(str(self.model_path), providers=["CPUExecutionProvider"])
        self.input_name = self.session.get_inputs()[0].name

    def predict_tensor(self, batch_chw: np.ndarray, top_k: int = 3) -> List[Tuple[str, float]]:
        logits = self.session.run(None, {self.input_name: batch_chw.astype(np.float32)})[0][0]
        shifted = logits - np.max(logits)
        probs = np.exp(shifted) / np.sum(np.exp(shifted))
        ranked = sorted(enumerate(probs.tolist()), key=lambda x: x[1], reverse=True)
        return [
            (self.classes[idx] if idx < len(self.classes) else str(idx), round(float(prob), 4))
            for idx, prob in ranked[:top_k]
        ]
