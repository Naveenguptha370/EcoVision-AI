"""Admin monitoring and system overview service."""

from __future__ import annotations

import json
from pathlib import Path

from sqlalchemy.orm import Session

from backend.app.db.models import Classification, ClassificationFeedback, User
from backend.app.schemas.admin import AdminOverviewResponse
from backend.app.services.inference_service import get_inference_service

REGISTRY_PATH = Path("ml/datasets/dataset_registry.json")


def get_admin_overview(db: Session) -> AdminOverviewResponse:
    total_users = db.query(User).count()
    active_users = db.query(User).filter(User.is_active.is_(True)).count()
    total_classifications = db.query(Classification).count()
    uncertain_count = db.query(Classification).filter(Classification.is_uncertain.is_(True)).count()
    total_feedback = db.query(ClassificationFeedback).count()

    uncertain_rate = round((uncertain_count / total_classifications) * 100, 1) if total_classifications else 0.0
    datasets = []
    if REGISTRY_PATH.exists():
        try:
            datasets = json.loads(REGISTRY_PATH.read_text(encoding="utf-8")).get("datasets", [])
        except Exception:
            datasets = []

    return AdminOverviewResponse(
        total_users=total_users,
        active_users=active_users,
        total_classifications=total_classifications,
        total_feedback=total_feedback,
        uncertain_rate=uncertain_rate,
        model_info=get_inference_service().get_model_info(),
        dataset_registry=datasets,
        system_status="healthy",
    )
