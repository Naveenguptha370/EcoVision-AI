"""Model and category metadata endpoints."""

from fastapi import APIRouter

from backend.app.services.inference_service import get_inference_service
from backend.app.services.waste_categories import list_all_categories

router = APIRouter(tags=["Model"])


@router.get("/model/info")
def model_info():
    return get_inference_service().get_model_info()


@router.get("/categories")
def categories():
    return {"categories": list_all_categories()}
