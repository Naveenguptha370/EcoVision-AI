"""Real-data analytics aggregations from stored classifications."""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timedelta, timezone
from typing import Optional

from sqlalchemy.orm import Session

from backend.app.db.models import Classification, User
from backend.app.schemas.analytics import AnalyticsSummaryResponse, CategoryCount, TimeSeriesPoint
from backend.app.services.waste_categories import get_category_meta


def compute_analytics(db: Session, user: Optional[User] = None, include_all: bool = False) -> AnalyticsSummaryResponse:
    query = db.query(Classification)
    if not include_all and user is not None:
        query = query.filter(Classification.user_id == user.id)
    rows = query.all()

    total = len(rows)
    recyclable = sum(1 for r in rows if r.recyclability == "recyclable")
    non_recyclable = sum(1 for r in rows if r.recyclability == "non_recyclable")
    conditional = sum(1 for r in rows if r.recyclability == "conditional")
    uncertain = sum(1 for r in rows if r.is_uncertain)
    avg_conf = round(sum(r.confidence for r in rows) / total, 4) if total else 0.0

    cat_counts: dict[str, int] = defaultdict(int)
    for r in rows:
        cat_counts[r.predicted_category] += 1

    distribution = [
        CategoryCount(
            category=cat,
            display_name=get_category_meta(cat)["display_name"],
            count=cnt,
            percentage=round((cnt / total) * 100, 1) if total else 0.0,
        )
        for cat, cnt in sorted(cat_counts.items(), key=lambda x: x[1], reverse=True)
    ]

    now = datetime.now(timezone.utc)
    weekly_buckets: dict[str, dict[str, int]] = {}
    for i in range(6, -1, -1):
        day = (now - timedelta(days=i)).strftime("%Y-%m-%d")
        weekly_buckets[day] = {"total": 0, "recyclable": 0, "non_recyclable": 0, "conditional": 0}

    monthly_buckets: dict[str, dict[str, int]] = {}
    for i in range(5, -1, -1):
        month_dt = now - timedelta(days=30 * i)
        key = month_dt.strftime("%Y-%m")
        monthly_buckets[key] = {"total": 0, "recyclable": 0, "non_recyclable": 0, "conditional": 0}

    for r in rows:
        ts = r.created_at
        day_key = ts.strftime("%Y-%m-%d")
        if day_key in weekly_buckets:
            weekly_buckets[day_key]["total"] += 1
            if r.recyclability in weekly_buckets[day_key]:
                weekly_buckets[day_key][r.recyclability] += 1

        month_key = ts.strftime("%Y-%m")
        if month_key in monthly_buckets:
            monthly_buckets[month_key]["total"] += 1
            if r.recyclability in monthly_buckets[month_key]:
                monthly_buckets[month_key][r.recyclability] += 1

    weekly_trend = [TimeSeriesPoint(period=k, **v) for k, v in weekly_buckets.items()]
    monthly_trend = [TimeSeriesPoint(period=k, **v) for k, v in monthly_buckets.items()]

    return AnalyticsSummaryResponse(
        total_analyzed=total,
        recyclable_count=recyclable,
        non_recyclable_count=non_recyclable,
        conditional_count=conditional,
        uncertain_count=uncertain,
        average_confidence=avg_conf,
        material_distribution=distribution,
        weekly_trend=weekly_trend,
        monthly_trend=monthly_trend,
    )
