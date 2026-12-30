"""Waste classification and feedback schemas."""

from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class TopPrediction(BaseModel):
    category: str
    display_name: str
    confidence: float
    recyclability: str


class ClassificationResponse(BaseModel):
    id: int
    filename: str
    source: str
    predicted_category: str
    display_name: str
    recyclability: str
    bin_color: str
    confidence: float
    is_uncertain: bool
    uncertainty_reason: str | None = None
    explanation: str
    disposal_tip: str
    contamination_note: str
    top_predictions: List[TopPrediction]
    model_version: str
    model_loaded: bool
    image_width: int
    image_height: int
    inference_ms: float
    created_at: datetime


class ClassificationListResponse(BaseModel):
    items: List[ClassificationResponse]
    total: int
    limit: int
    offset: int


class FeedbackCreateRequest(BaseModel):
    is_correct: bool
    corrected_category: str | None = Field(default=None, max_length=64)
    comment: str | None = Field(default=None, max_length=500)


class FeedbackResponse(BaseModel):
    id: int
    classification_id: int
    is_correct: bool
    corrected_category: str | None = None
    comment: str | None = None
    created_at: datetime
