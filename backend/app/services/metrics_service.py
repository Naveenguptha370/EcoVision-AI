"""Prometheus exposition format metrics renderer."""

from __future__ import annotations

from sqlalchemy.orm import Session

from backend.app.db.models import Classification, User


def render_prometheus_metrics(db: Session) -> str:
    total_users = db.query(User).count()
    total_cls = db.query(Classification).count()
    uncertain_cls = db.query(Classification).filter(Classification.is_uncertain.is_(True)).count()

    lines = [
        "# HELP ecovision_users_total Total registered users.",
        "# TYPE ecovision_users_total gauge",
        f"ecovision_users_total {total_users}",
        "# HELP ecovision_classifications_total Total stored classifications.",
        "# TYPE ecovision_classifications_total counter",
        f"ecovision_classifications_total {total_cls}",
        "# HELP ecovision_uncertain_classifications_total Total uncertain classifications.",
        "# TYPE ecovision_uncertain_classifications_total counter",
        f"ecovision_uncertain_classifications_total {uncertain_cls}",
        "",
    ]
    return "\n".join(lines)
