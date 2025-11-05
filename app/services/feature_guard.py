from fastapi import HTTPException
from app.models.school import School

def ensure_homework_enabled(school: School):
    if not school.settings or not school.settings.homework_enabled:
        raise HTTPException(status_code=403, detail="Homework module is disabled for this school")

def ensure_attendance_enabled(school: School):
    if not school.settings or not school.settings.attendance_enabled:
        raise HTTPException(status_code=403, detail="Attendance module is disabled for this school")

def ensure_fee_module_enabled(school: School):
    if not school.settings or not school.settings.fee_module_enabled:
        raise HTTPException(status_code=403, detail="Fee module is disabled for this school")

def ensure_leave_enabled(school: School):
    if not school.settings or not school.settings.leave_enabled:
        raise HTTPException(status_code=403, detail="Leave system is disabled for this school")
