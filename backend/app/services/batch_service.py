"""Batch image classification helper with per-item error isolation."""

from __future__ import annotations

from typing import Dict, List, Tuple

from sqlalchemy.orm import Session

from backend.app.core.exceptions import EcoVisionError
from backend.app.db.models import User
from backend.app.services.classification_service import classify_and_save

MAX_BATCH_SIZE = 10


def classify_batch(
    db: Session,
    uploads: List[Tuple[str, str | None, bytes]],
    user: User | None = None,
    max_items: int = MAX_BATCH_SIZE,
) -> Dict[str, object]:
    if len(uploads) > max_items:
        raise EcoVisionError(f"Batch exceeds maximum allowed size of {max_items} images.")

    results: List[Dict[str, object]] = []
    errors: List[Dict[str, str]] = []
    for filename, content_type, data in uploads:
        try:
            pred = classify_and_save(
                db=db,
                content=data,
                filename=filename,
                content_type=content_type,
                source="upload",
                user=user,
            )
            results.append(pred.model_dump(mode="json"))
        except EcoVisionError as exc:
            errors.append({"filename": filename, "code": exc.code, "message": exc.message})

    return {
        "submitted": len(uploads),
        "succeeded": len(results),
        "failed": len(errors),
        "results": results,
        "errors": errors,
    }
