"""Visual evaluation reports using Matplotlib."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot_confusion_matrix(report: dict, output_path: Path) -> Path:
    cm = np.array(report["confusion_matrix"])
    classes = report["class_names"]

    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(cm, interpolation="nearest", cmap=plt.cm.Greens)
    ax.figure.colorbar(im, ax=ax)
    ax.set(
        xticks=np.arange(len(classes)),
        yticks=np.arange(len(classes)),
        xticklabels=classes,
        yticklabels=classes,
        title="EcoVision AI — Confusion Matrix",
        ylabel="True Label",
        xlabel="Predicted Label",
    )
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")

    thresh = cm.max() / 2.0 if cm.size else 0
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, format(cm[i, j], "d"), ha="center", va="center", color="white" if cm[i, j] > thresh else "black")

    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path


def plot_per_class_f1(report: dict, output_path: Path) -> Path:
    classes = report["class_names"]
    scores = [report["per_class"].get(c, {}).get("f1-score", 0.0) for c in classes]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(classes, scores, color="#16a34a")
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("F1 Score")
    ax.set_title("EcoVision AI — Per-Class F1 Score")
    ax.bar_label(bars, fmt="%.3f", padding=3)
    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Render visual reports from evaluation_report.json")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("ml/evaluation/outputs"))
    args = parser.parse_args()
    data = json.loads(args.report.read_text(encoding="utf-8"))
    cm_path = plot_confusion_matrix(data, args.output_dir / "confusion_matrix.png")
    f1_path = plot_per_class_f1(data, args.output_dir / "per_class_f1.png")
    print(f"Saved {cm_path} and {f1_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
