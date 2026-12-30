"""Server-side CSV export helper for classification history."""

from __future__ import annotations

import csv
import io
from typing import Iterable

from backend.app.db.models import Classification


def _neutralize_formula(value: str) -> str:
    if value and value[0] in {"=", "+", "-", "@"}:
        return f"'{value}"
    return value


def classifications_to_csv(records: Iterable[Classification]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow([
        "id",
        "filename",
        "source",
        "predicted_category",
        "recyclability",
        "confidence",
        "is_uncertain",
        "model_version",
        "created_at",
    ])
    for r in records:
        writer.writerow([
            r.id,
            _neutralize_formula(r.filename),
            r.source,
            r.predicted_category,
            r.recyclability,
            r.confidence,
            r.is_uncertain,
            r.model_version,
            r.created_at.isoformat() if r.created_at else "",
        ])
    return buf.getvalue()
