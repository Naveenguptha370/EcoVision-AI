"""Aggregate classifications by recommended recycling bin color."""

from __future__ import annotations

from collections import Counter
from typing import Dict, List

from sqlalchemy.orm import Session

from backend.app.db.models import Classification
from backend.app.services.waste_categories import get_category_meta


def compute_bin_breakdown(db: Session) -> List[Dict[str, object]]:
    rows = db.query(Classification.predicted_category).all()
    counts: Counter[str] = Counter()
    for (category_key,) in rows:
        meta = get_category_meta(category_key)
        counts[meta["bin_color"]] += 1

    total = sum(counts.values())
    return [
        {
            "bin_color": color,
            "count": count,
            "percentage": round((count / total) * 100.0, 1) if total else 0.0,
        }
        for color, count in counts.most_common()
    ]
