"""Classification workflow orchestration and DB persistence."""

from __future__ import annotations

import json
from typing import Optional, Tuple

from sqlalchemy.orm import Session

from backend.app.core.exceptions import ResourceNotFoundError
from backend.app.db.models import Classification, ClassificationFeedback, User
from backend.app.schemas.classification import ClassificationResponse, TopPrediction
from backend.app.services.image_preprocessing import validate_and_preprocess
from backend.app.services.inference_service import get_inference_service
from backend.app.services.waste_categories import get_category_meta


def to_response(record: Classification) -> ClassificationResponse:
    meta = get_category_meta(record.predicted_category)
    top_preds = [TopPrediction(**p) for p in json.loads(record.top_predictions_json)]
    return ClassificationResponse(
        id=record.id,
        filename=record.filename,
        source=record.source,
        predicted_category=record.predicted_category,
        display_name=record.display_name,
        recyclability=record.recyclability,
        bin_color=meta["bin_color"],
        confidence=record.confidence,
        is_uncertain=record.is_uncertain,
        uncertainty_reason=record.uncertainty_reason,
        explanation=record.explanation,
        disposal_tip=meta["disposal_tip"],
        contamination_note=meta["contamination_note"],
        top_predictions=top_preds,
        model_version=record.model_version,
        model_loaded=record.model_loaded,
        image_width=record.image_width,
        image_height=record.image_height,
        inference_ms=record.inference_ms,
        created_at=record.created_at,
    )


def classify_and_save(
    db: Session,
    content: bytes,
    filename: str,
    content_type: str | None,
    source: str = "upload",
    user: Optional[User] = None,
) -> ClassificationResponse:
    prep = validate_and_preprocess(content, content_type)
    service = get_inference_service()
    result = service.predict(prep)

    record = Classification(
        user_id=user.id if user else None,
        filename=(filename or "upload.jpg")[:255],
        source=source if source in {"upload", "camera"} else "upload",
        predicted_category=result.predicted_category,
        display_name=result.display_name,
        recyclability=result.recyclability,
        confidence=result.confidence,
        is_uncertain=result.is_uncertain,
        uncertainty_reason=result.uncertainty_reason,
        explanation=result.explanation,
        top_predictions_json=json.dumps(result.top_predictions),
        model_version=result.model_version,
        model_loaded=result.model_loaded,
        image_width=prep.width,
        image_height=prep.height,
        inference_ms=result.inference_ms,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return to_response(record)


def list_classifications(
    db: Session,
    user: Optional[User] = None,
    category: Optional[str] = None,
    recyclability: Optional[str] = None,
    limit: int = 20,
    offset: int = 0,
    include_all: bool = False,
) -> Tuple[list[ClassificationResponse], int]:
    query = db.query(Classification)
    if not include_all and user is not None:
        query = query.filter(Classification.user_id == user.id)
    if category:
        query = query.filter(Classification.predicted_category == category)
    if recyclability:
        query = query.filter(Classification.recyclability == recyclability)

    total = query.count()
    items = query.order_by(Classification.created_at.desc()).offset(offset).limit(limit).all()
    return [to_response(r) for r in items], total


def get_classification_by_id(db: Session, classification_id: int) -> Classification:
    record = db.query(Classification).filter(Classification.id == classification_id).first()
    if not record:
        raise ResourceNotFoundError(f"Classification {classification_id} not found.")
    return record


def submit_feedback(
    db: Session,
    classification_id: int,
    is_correct: bool,
    corrected_category: str | None = None,
    comment: str | None = None,
    user: Optional[User] = None,
) -> ClassificationFeedback:
    get_classification_by_id(db, classification_id)
    fb = ClassificationFeedback(
        classification_id=classification_id,
        user_id=user.id if user else None,
        is_correct=is_correct,
        corrected_category=corrected_category,
        comment=comment,
    )
    db.add(fb)
    db.commit()
    db.refresh(fb)
    return fb
