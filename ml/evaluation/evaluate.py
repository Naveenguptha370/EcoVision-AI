"""Model evaluation pipeline: Accuracy, Precision, Recall, F1, Confusion Matrix."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)


def compute_metrics(
    y_true: Sequence[int],
    y_pred: Sequence[int],
    class_names: List[str],
) -> Dict[str, Any]:
    """Compute comprehensive classification metrics from true and predicted indices."""
    labels = list(range(len(class_names)))
    return {
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 5),
        "precision_macro": round(float(precision_score(y_true, y_pred, average="macro", zero_division=0)), 5),
        "recall_macro": round(float(recall_score(y_true, y_pred, average="macro", zero_division=0)), 5),
        "f1_macro": round(float(f1_score(y_true, y_pred, average="macro", zero_division=0)), 5),
        "f1_weighted": round(float(f1_score(y_true, y_pred, average="weighted", zero_division=0)), 5),
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        "per_class": classification_report(
            y_true,
            y_pred,
            labels=labels,
            target_names=class_names,
            output_dict=True,
            zero_division=0,
        ),
        "class_names": class_names,
        "num_samples": len(y_true),
    }


def evaluate_checkpoint(checkpoint_path: Path, test_dir: Path, batch_size: int = 32, output_dir: Path | None = None) -> Dict[str, Any]:
    import torch
    from torch.utils.data import DataLoader
    from torchvision.datasets import ImageFolder

    from ml.preprocessing.transforms import build_eval_transforms
    from ml.training.model import build_classifier

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    ckpt = torch.load(checkpoint_path, map_location=device, weights_only=True)
    classes = ckpt["classes"]
    model = build_classifier(ckpt["architecture"], num_classes=len(classes), pretrained=False).to(device)
    model.load_state_dict(ckpt["state_dict"])
    model.eval()

    ds = ImageFolder(test_dir, transform=build_eval_transforms(ckpt.get("image_size", 224)))
    loader = DataLoader(ds, batch_size=batch_size, shuffle=False)

    y_true, y_pred = [], []
    with torch.no_grad():
        for inputs, targets in loader:
            outputs = model(inputs.to(device))
            y_true.extend(targets.tolist())
            y_pred.extend(outputs.argmax(dim=1).cpu().tolist())

    report = compute_metrics(y_true, y_pred, classes)
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "evaluation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate trained EcoVision AI checkpoint")
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--test-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("ml/evaluation/outputs"))
    args = parser.parse_args()
    report = evaluate_checkpoint(args.checkpoint, args.test_dir, output_dir=args.output_dir)
    print(json.dumps({k: report[k] for k in ["accuracy", "precision_macro", "recall_macro", "f1_macro", "num_samples"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
