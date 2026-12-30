"""Optional multi-object waste detector adapter interface (e.g., YOLOv8)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List


@dataclass
class DetectionBox:
    label: str
    confidence: float
    x1: float
    y1: float
    x2: float
    y2: float

    def to_dict(self) -> dict:
        return asdict(self)


class WasteObjectDetector:
    """Loads an optional YOLO weights file when ultralytics is installed."""

    def __init__(self, weights_path: Path | str | None = None, conf_threshold: float = 0.35) -> None:
        self.weights_path = Path(weights_path) if weights_path else None
        self.conf_threshold = conf_threshold
        self.model = None
        if self.weights_path and self.weights_path.exists():
            try:
                from ultralytics import YOLO  # type: ignore

                self.model = YOLO(str(self.weights_path))
            except Exception:
                self.model = None

    @property
    def is_available(self) -> bool:
        return self.model is not None

    def detect(self, image_path: Path) -> List[DetectionBox]:
        if not self.is_available:
            return []
        results = self.model.predict(source=str(image_path), conf=self.conf_threshold, verbose=False)
        boxes: List[DetectionBox] = []
        for r in results:
            names = r.names
            for b in r.boxes:
                xyxy = b.xyxy[0].tolist()
                cls_id = int(b.cls[0].item())
                boxes.append(
                    DetectionBox(
                        label=str(names.get(cls_id, cls_id)),
                        confidence=round(float(b.conf[0].item()), 4),
                        x1=round(xyxy[0], 1),
                        y1=round(xyxy[1], 1),
                        x2=round(xyxy[2], 1),
                        y2=round(xyxy[3], 1),
                    )
                )
        return boxes
