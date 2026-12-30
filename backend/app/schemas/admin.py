"""Admin monitoring response schemas."""

from typing import Any, Dict, List

from pydantic import BaseModel


class AdminOverviewResponse(BaseModel):
    total_users: int
    active_users: int
    total_classifications: int
    total_feedback: int
    uncertain_rate: float
    model_info: Dict[str, Any]
    dataset_registry: List[Dict[str, Any]]
    system_status: str
