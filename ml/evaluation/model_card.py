"""Generate a standardized Markdown model card from real evaluation metrics."""

from __future__ import annotations

from typing import Any, Dict


def generate_model_card(
    architecture: str,
    dataset_summary: str,
    report: Dict[str, Any],
    limitations: str = "Performance degrades on heavily soiled, occluded, or composite waste items.",
) -> str:
    return (
        f"# EcoVision AI Model Card — {architecture}\n\n"
        f"## Dataset\n{dataset_summary}\n\n"
        f"## Verified Evaluation Metrics (Held-Out Test Split)\n"
        f"- **Samples:** {report.get('num_samples', 'N/A')}\n"
        f"- **Accuracy:** {report.get('accuracy', 'N/A')}\n"
        f"- **Macro Precision:** {report.get('precision_macro', 'N/A')}\n"
        f"- **Macro Recall:** {report.get('recall_macro', 'N/A')}\n"
        f"- **Macro F1:** {report.get('f1_macro', 'N/A')}\n"
        f"- **Weighted F1:** {report.get('f1_weighted', 'N/A')}\n\n"
        f"## Limitations\n{limitations}\n"
    )
