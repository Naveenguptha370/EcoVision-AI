"""Waste image upload, camera capture, and feedback endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from backend.app.core.security import get_current_user, get_optional_user
from backend.app.db.database import get_db
from backend.app.db.models import User
from backend.app.schemas.classification import (
    ClassificationResponse,
    FeedbackCreateRequest,
    FeedbackResponse,
)
from backend.app.schemas.common import MessageResponse
from backend.app.services.batch_service import classify_batch
from backend.app.services.classification_service import (
    classify_and_save,
    get_classification_by_id,
    submit_feedback,
    to_response,
)

router = APIRouter(prefix="/classifications", tags=["Classifications"])


@router.post("/predict", response_model=ClassificationResponse, status_code=status.HTTP_201_CREATED)
async def predict_upload(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    content = await file.read()
    return classify_and_save(
        db=db,
        content=content,
        filename=file.filename or "upload.jpg",
        content_type=file.content_type,
        source="upload",
        user=current_user,
    )


@router.post("/camera", response_model=ClassificationResponse, status_code=status.HTTP_201_CREATED)
async def predict_camera(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    content = await file.read()
    return classify_and_save(
        db=db,
        content=content,
        filename=file.filename or "camera_frame.jpg",
        content_type=file.content_type,
        source="camera",
        user=current_user,
    )


@router.get("/{classification_id}", response_model=ClassificationResponse)
def get_one(classification_id: int, db: Session = Depends(get_db)):
    record = get_classification_by_id(db, classification_id)
    return to_response(record)


@router.delete("/{classification_id}", response_model=MessageResponse)
def delete_one(
    classification_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    record = get_classification_by_id(db, classification_id)
    if record.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not permitted to delete this record.")
    db.delete(record)
    db.commit()
    return MessageResponse(message="Classification deleted.")


@router.post("/{classification_id}/feedback", response_model=FeedbackResponse, status_code=status.HTTP_201_CREATED)
def add_feedback(
    classification_id: int,
    payload: FeedbackCreateRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    fb = submit_feedback(
        db=db,
        classification_id=classification_id,
        is_correct=payload.is_correct,
        corrected_category=payload.corrected_category,
        comment=payload.comment,
        user=current_user,
    )
    return fb


@router.post("/batch", status_code=status.HTTP_200_OK)
async def predict_batch(
    files: List[UploadFile] = File(...),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    uploads = []
    for f in files:
        content = await f.read()
        uploads.append((f.filename or "upload.jpg", f.content_type, content))
    return classify_batch(db=db, uploads=uploads, user=current_user)
