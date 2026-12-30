"""Recycling education and segregation rules service."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.db.models import RecyclingRule


def get_recycling_rules(
    db: Session,
    category: Optional[str] = None,
    region: Optional[str] = None,
) -> List[RecyclingRule]:
    query = db.query(RecyclingRule)
    if category:
        query = query.filter(RecyclingRule.category_key == category)
    if region:
        region_matches = query.filter(RecyclingRule.region.ilike(region)).all()
        if region_matches:
            return region_matches
    return query.order_by(RecyclingRule.id.asc()).all()
