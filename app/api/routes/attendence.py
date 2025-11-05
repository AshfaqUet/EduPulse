from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from app.db.session import get_db
from app.dependencies.auth import teacher_required, admin_required
from app.models.attendence import Attendance
from app.models.student import Student
from app.schemas.user import UserRole
from app.services.feature_guard import ensure_attendance_enabled
from app.tasks.notifications import notify_absent_parents

router = APIRouter()

@router.post("/attendance/mark/{student_id}")
def mark_present(student_id: int, db: Session = Depends(get_db), user=Depends(teacher_required)):
    ensure_attendance_enabled(user.school)
    today = date.today()
    existing = db.query(Attendance).filter_by(student_id=student_id, date=today).first()
    if existing:
        return {"message": "Already marked"}

    record = Attendance(student_id=student_id, date=today)
    db.add(record)
    db.commit()
    return {"message": "Attendance marked"}

@router.post("/attendance/notify-absent")
def send_absent_notifications(db: Session = Depends(get_db), user=Depends(admin_required)):
    ensure_attendance_enabled(user.school)

    today = date.today()

    if user.role == UserRole.SUPERADMIN:
        students = db.query(Student).all()
    else:
        students = db.query(Student).filter(school_id = user.school_id).all()

    student_ids = {s.id for s in students}

    present_ids = {a.student_id for a in db.query(Attendance).filter(date = today).all()}
    absent_ids = student_ids - present_ids

    absentees = []
    for s in students:
        if s.id in absent_ids and s.parent:
            absentees.append({
                "email": s.parent.email,
                "phone": s.parent.phone
            })

    notify_absent_parents.delay(absentees, str(today))
    return {"message": f"Absent notifications scheduled for {len(absentees)} students."}
