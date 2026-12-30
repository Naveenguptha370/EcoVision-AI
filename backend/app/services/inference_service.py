"""Reproducible waste classification inference service."""

from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

from backend.app.core.config import get_settings
from backend.app.core.logging import get_logger
from backend.app.services.image_preprocessing import PreprocessedImage
from backend.app.services.waste_categories import build_explanation, get_category_meta
from ml.categories import CATEGORY_KEYS

logger = get_logger(__name__)


@dataclass
class InferenceResult:
    predicted_category: str
    display_name: str
    recyclability: str
    bin_color: str
    confidence: float
    is_uncertain: bool
    uncertainty_reason: str | None
    explanation: str
    disposal_tip: str
    contamination_note: str
    top_predictions: List[Dict]
    model_version: str
    model_loaded: bool
    inference_ms: float


class WasteInferenceService:
    """Loads a trained PyTorch checkpoint when available, otherwise reports demo baseline."""

    def __init__(self) -> None:
        self.settings = get_settings()
        self.model = None
        self.classes: List[str] = list(CATEGORY_KEYS)
        self.model_loaded = False
        self.model_version = "baseline-untrained-v1"
        self.architecture = self.settings.MODEL_ARCHITECTURE
        self.image_size = 224
        self._try_load_model()

    def _try_load_model(self) -> None:
        model_path = Path(self.settings.MODEL_PATH)
        if not model_path.exists():
            logger.info("No trained model checkpoint found at %s; running in transparent baseline mode.", model_path)
            return
        try:
            import torch

            from ml.training.model import build_classifier

            ckpt = torch.load(model_path, map_location="cpu", weights_only=True)
            self.classes = ckpt.get("classes", list(CATEGORY_KEYS))
            self.architecture = ckpt.get("architecture", self.settings.MODEL_ARCHITECTURE)
            self.image_size = ckpt.get("image_size", 224)
            model = build_classifier(self.architecture, num_classes=len(self.classes), pretrained=False)
            model.load_state_dict(ckpt["state_dict"])
            model.eval()
            self.model = model
            self.model_loaded = True
            self.model_version = f"{self.architecture}-trained"
            logger.info("Loaded trained checkpoint from %s (%d classes).", model_path, len(self.classes))
        except Exception as exc:
            logger.warning("Failed to load model checkpoint %s: %s", model_path, exc)
            self.model = None
            self.model_loaded = False

    def _predict_baseline(self, prep: PreprocessedImage) -> List[tuple[str, float]]:
        """Deterministic color/aspect heuristic solely for demo pipeline verification when no weights exist."""
        r, g, b = prep.mean_rgb
        aspect = prep.width / max(prep.height, 1)
        scores = {k: 0.08 for k in CATEGORY_KEYS}

        if g > r * 1.08 and g > b * 1.08:
            scores["organic_waste"] += 0.34
            scores["glass"] += 0.14
        elif b > r * 1.12 and b > g * 1.05:
            scores["plastic"] += 0.30
            scores["paper"] += 0.16
        elif r > 150 and g > 120 and b < 110:
            scores["cardboard"] += 0.32
            scores["paper"] += 0.12
        elif abs(r - g) < 18 and abs(g - b) < 18 and 90 <= prep.brightness * 255 <= 210:
            scores["metal"] += 0.28
            scores["electronic_waste"] += 0.16
        elif prep.brightness < 0.25:
            scores["electronic_waste"] += 0.24
            scores["general_waste"] += 0.20
        elif prep.brightness > 0.80:
            scores["paper"] += 0.32
            scores["plastic"] += 0.12
        else:
            scores["general_waste"] += 0.22
            scores["other_non_recyclable"] += 0.14

        if aspect > 1.35:
            scores["cardboard"] += 0.06
        total = sum(scores.values())
        ranked = sorted(((k, v / total) for k, v in scores.items()), key=lambda x: x[1], reverse=True)
        return ranked

    def predict(self, prep: PreprocessedImage, top_k: int = 3) -> InferenceResult:
        t0 = time.perf_counter()

        if self.model_loaded and self.model is not None:
            import torch

            from ml.preprocessing.transforms import build_eval_transforms

            transform = build_eval_transforms(self.image_size)
            tensor = transform(prep.image).unsqueeze(0)
            with torch.no_grad():
                probs = torch.softmax(self.model(tensor), dim=1)[0].tolist()
            ranked = sorted(zip(self.classes, probs), key=lambda x: x[1], reverse=True)
        else:
            ranked = self._predict_baseline(prep)

        top_key, top_conf = ranked[0]
        second_conf = ranked[1][1] if len(ranked) > 1 else 0.0
        meta = get_category_meta(top_key)

        reasons: List[str] = []
        if not self.model_loaded:
            reasons.append("No trained model weights are loaded; baseline demo heuristic used.")
        if top_conf < self.settings.MODEL_CONFIDENCE_THRESHOLD:
            reasons.append(f"Confidence ({top_conf:.0%}) is below threshold ({self.settings.MODEL_CONFIDENCE_THRESHOLD:.0%}).")
        if (top_conf - second_conf) < self.settings.MODEL_UNCERTAINTY_MARGIN:
            reasons.append("Top two material predictions are very close.")
        if prep.is_low_quality and prep.quality_note:
            reasons.append(prep.quality_note)

        is_uncertain = len(reasons) > 0
        uncertainty_reason = " ".join(reasons) if reasons else None
        top_preds = [
            {
                "category": k,
                "display_name": get_category_meta(k)["display_name"],
                "confidence": round(float(c), 4),
                "recyclability": get_category_meta(k)["recyclability"],
            }
            for k, c in ranked[:top_k]
        ]

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        explanation = build_explanation(top_key, float(top_conf), is_uncertain, self.model_loaded)

        return InferenceResult(
            predicted_category=top_key,
            display_name=meta["display_name"],
            recyclability=meta["recyclability"],
            bin_color=meta["bin_color"],
            confidence=round(float(top_conf), 4),
            is_uncertain=is_uncertain,
            uncertainty_reason=uncertainty_reason,
            explanation=explanation,
            disposal_tip=meta["disposal_tip"],
            contamination_note=meta["contamination_note"],
            top_predictions=top_preds,
            model_version=self.model_version,
            model_loaded=self.model_loaded,
            inference_ms=round(elapsed_ms, 2),
        )

    def get_model_info(self) -> Dict:
        return {
            "architecture": self.architecture,
            "model_version": self.model_version,
            "model_loaded": self.model_loaded,
            "model_path": self.settings.MODEL_PATH,
            "num_classes": len(self.classes),
            "classes": self.classes,
            "confidence_threshold": self.settings.MODEL_CONFIDENCE_THRESHOLD,
            "uncertainty_margin": self.settings.MODEL_UNCERTAINTY_MARGIN,
            "metrics_available": False,
            "metrics_note": "No verified evaluation report is bundled until trained on a local dataset.",
        }


_service_instance: WasteInferenceService | None = None


def get_inference_service() -> WasteInferenceService:
    global _service_instance
    if _service_instance is None:
        _service_instance = WasteInferenceService()
    return _service_instance
