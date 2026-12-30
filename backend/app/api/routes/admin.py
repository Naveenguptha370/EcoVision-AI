"""Role-protected administrator endpoints."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.app.core.security import require_admin
from backend.app.db.database import get_db
from backend.app.db.models import AuditLog, User
from backend.app.schemas.admin import AdminOverviewResponse
from backend.app.schemas.user import AdminUserUpdateRequest, UserResponse
from backend.app.services.admin_service import get_admin_overview

router = APIRouter(prefix="/admin", tags=["Admin"], dependencies=[Depends(require_admin)])


@router.get("/overview", response_model=AdminOverviewResponse)
def overview(db: Session = Depends(get_db)):
    return get_admin_overview(db)


@router.get("/users", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).order_by(User.created_at.desc()).all()


@router.patch("/users/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    payload: AdminUserUpdateRequest,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    if payload.role is not None:
        user.role = payload.role
    if payload.is_active is not None:
        user.is_active = payload.is_active
    db.add(AuditLog(actor_user_id=admin.id, action="update_user", target=f"user:{user.id}"))
    db.commit()
    db.refresh(user)
    return user
