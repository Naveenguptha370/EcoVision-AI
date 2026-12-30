"""Recycling education endpoints with optional Redis/in-memory TTL caching."""

from typing import List, Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.core.cache import get_cache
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
    cache = get_cache()
    cache_key = f"education:rules:{category or 'all'}:{region or 'all'}"
    cached = cache.get(cache_key)
    if cached is not None:
        return cached
    rules = get_recycling_rules(db=db, category=category, region=region)
    serialized = [RecyclingRuleResponse.model_validate(r).model_dump() for r in rules]
    cache.set(cache_key, serialized, ttl_seconds=60)
    return serialized
