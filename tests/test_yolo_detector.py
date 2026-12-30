"""Unit tests for optional YOLOv8 waste detector adapter."""

from pathlib import Path

from ml.inference.detector import DetectionBox, WasteObjectDetector


def test_detector_gracefully_unavailable_without_weights():
    detector = WasteObjectDetector(weights_path=Path("nonexistent_yolo.pt"))
    assert detector.is_available is False
    assert detector.detect(Path("sample.jpg")) == []


def test_detection_box_serializes_cleanly():
    box = DetectionBox(label="plastic", confidence=0.91, x1=10.0, y1=20.0, x2=100.0, y2=200.0)
    assert box.to_dict() == {
        "label": "plastic",
        "confidence": 0.91,
        "x1": 10.0,
        "y1": 20.0,
        "x2": 100.0,
        "y2": 200.0,
    }
