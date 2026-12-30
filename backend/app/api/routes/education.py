"""Recycling education endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.db.database import get_db
from backend.app.schemas.education import RecyclingRuleResponse
from backend.app.services.education_service import get_recycling_rules

router = APIRouter(prefix="/education", tags=["Education"])


@router.get("/rules", response_model=List[RecyclingRuleResponse])
def list_rules(
    category: Optional[str] = None,
    region: Optional[str] = None,
    db: Session = Depends(get_db),
):
    return get_recycling_rules(db=db, category=category, region=region)
