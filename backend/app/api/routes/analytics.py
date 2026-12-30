"""Real-data analytics endpoints."""

from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.core.security import get_optional_user
from backend.app.db.database import get_db
from backend.app.db.models import User
from backend.app.schemas.analytics import AnalyticsSummaryResponse
from backend.app.services.analytics_service import compute_analytics

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/summary", response_model=AnalyticsSummaryResponse)
def get_summary(
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    include_all = current_user is None or current_user.role == "admin"
    return compute_analytics(db=db, user=current_user, include_all=include_all)
