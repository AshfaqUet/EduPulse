from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.setting import SchoolSettingOut, SchoolSettingUpdate
from app.models import SchoolSetting
from app.dependencies.auth import require_admin_or_superadmin, get_current_user

router = APIRouter()

@router.get("/school/settings", response_model=SchoolSettingOut)
def get_school_settings(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    require_admin_or_superadmin(current_user)

    settings = db.query(SchoolSetting).filter(SchoolSetting.school_id == current_user.school_id).first()
    if not settings:
        raise HTTPException(status_code=404, detail="Settings not found.")
    return settings


@router.patch("/school/settings", response_model=SchoolSettingOut)
def update_school_settings(
    payload: SchoolSettingUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    require_admin_or_superadmin(current_user)

    settings = db.query(SchoolSetting).filter(SchoolSetting.school_id == current_user.school_id).first()
    if not settings:
        raise HTTPException(status_code=404, detail="Settings not found.")

    for field, value in payload.dict(exclude_unset=True).items():
        setattr(settings, field, value)

    db.commit()
    db.refresh(settings)
    return settings