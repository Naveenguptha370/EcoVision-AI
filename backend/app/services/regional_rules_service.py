"""Admin CRUD helpers for region-specific recycling rules."""

from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from backend.app.core.exceptions import ResourceNotFoundError
from backend.app.db.models import RecyclingRule


def create_rule(
    db: Session,
    category_key: str,
    region: str,
    recyclability: str,
    bin_color: str,
    instructions: str,
    contamination_warning: str,
    environmental_fact: str,
) -> RecyclingRule:
    rule = RecyclingRule(
        category_key=category_key,
        region=region,
        recyclability=recyclability,
        bin_color=bin_color,
        instructions=instructions,
        contamination_warning=contamination_warning,
        environmental_fact=environmental_fact,
    )
    db.add(rule)
    db.commit()
    db.refresh(rule)
    return rule


def update_rule(db: Session, rule_id: int, **updates: Optional[str]) -> RecyclingRule:
    rule = db.query(RecyclingRule).filter(RecyclingRule.id == rule_id).first()
    if not rule:
        raise ResourceNotFoundError(f"Recycling rule {rule_id} not found.")
    for field, value in updates.items():
        if value is not None and hasattr(rule, field):
            setattr(rule, field, value)
    db.commit()
    db.refresh(rule)
    return rule


def delete_rule(db: Session, rule_id: int) -> None:
    rule = db.query(RecyclingRule).filter(RecyclingRule.id == rule_id).first()
    if not rule:
        raise ResourceNotFoundError(f"Recycling rule {rule_id} not found.")
    db.delete(rule)
    db.commit()
