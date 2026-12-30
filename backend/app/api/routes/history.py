"""Classification history endpoints."""

from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.app.core.security import get_optional_user
from backend.app.db.database import get_db
from backend.app.db.models import User
from backend.app.schemas.classification import ClassificationListResponse
from backend.app.services.classification_service import list_classifications

router = APIRouter(prefix="/history", tags=["History"])


@router.get("", response_model=ClassificationListResponse)
def get_history(
    category: Optional[str] = None,
    recyclability: Optional[str] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    include_all = current_user is not None and current_user.role == "admin"
    items, total = list_classifications(
        db=db,
        user=current_user,
        category=category,
        recyclability=recyclability,
        limit=limit,
        offset=offset,
        include_all=include_all or current_user is None,
    )
    return ClassificationListResponse(items=items, total=total, limit=limit, offset=offset)
