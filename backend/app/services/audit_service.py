"""Audit log recording and retrieval service."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from backend.app.db.models import AuditLog


def record_audit_event(
    db: Session,
    action: str,
    actor_user_id: Optional[int] = None,
    target: Optional[str] = None,
) -> AuditLog:
    entry = AuditLog(
        actor_user_id=actor_user_id,
        action=action[:120],
        target=target[:255] if target else None,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def list_audit_events(db: Session, limit: int = 50, offset: int = 0) -> List[AuditLog]:
    return (
        db.query(AuditLog)
        .order_by(AuditLog.created_at.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
