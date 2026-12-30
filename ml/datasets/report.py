"""Render Markdown class distribution summary from split_summary.json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict


def render_split_markdown(summary: Dict[str, object]) -> str:
    train = summary.get("train", {})
    val = summary.get("val", {})
    test = summary.get("test", {})
    classes = sorted(set(train.keys()) | set(val.keys()) | set(test.keys()))

    lines = [
        "| Category | Train | Val | Test | Total |",
        "|---|---:|---:|---:|---:|",
    ]
    total_tr = total_va = total_te = 0
    for cls in classes:
        tr = int(train.get(cls, 0))
        va = int(val.get(cls, 0))
        te = int(test.get(cls, 0))
        total_tr += tr
        total_va += va
        total_te += te
        lines.append(f"| `{cls}` | {tr} | {va} | {te} | {tr + va + te} |")
    lines.append(f"| **Total** | **{total_tr}** | **{total_va}** | **{total_te}** | **{total_tr + total_va + total_te}** |")
    return "\n".join(lines)


def render_from_file(summary_path: Path) -> str:
    data = json.loads(summary_path.read_text(encoding="utf-8"))
    return render_split_markdown(data)
