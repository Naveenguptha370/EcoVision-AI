"""User feedback aggregation utilities for model monitoring."""

from __future__ import annotations

from collections import Counter
from typing import Any, Dict

from sqlalchemy.orm import Session

from backend.app.db.models import ClassificationFeedback


def summarize_feedback(db: Session) -> Dict[str, Any]:
    rows = db.query(ClassificationFeedback).all()
    total = len(rows)
    correct = sum(1 for r in rows if r.is_correct)
    incorrect = total - correct
    corrections = Counter(
        r.corrected_category for r in rows if not r.is_correct and r.corrected_category
    )
    return {
        "total_feedback": total,
        "confirmed_correct": correct,
        "flagged_incorrect": incorrect,
        "agreement_rate": round(correct / total, 4) if total else 0.0,
        "top_corrections": [
            {"category": cat, "count": cnt} for cat, cnt in corrections.most_common(10)
        ],
    }
