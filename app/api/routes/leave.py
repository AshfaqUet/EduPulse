from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.auth import parent_required, teacher_required, admin_required
from app.db.session import get_db
from app.models.leave import LeaveRequest, LeaveStatus
from app.models.student import Student
from app.schemas.leave import LeaveCreate, LeaveOut
from app.services.feature_guard import ensure_leave_enabled
from app.services.notifications import send_whatsapp_message, send_email

router = APIRouter()

@router.post("/leave/", response_model=LeaveOut)
def request_leave(
    data: LeaveCreate,
    db: Session = Depends(get_db),
    current_user=Depends(parent_required)
):
    ensure_leave_enabled(current_user.school)
    student = db.query(Student).filter(Student.id == data.student_id).first()
    if not student or student.parent_id != current_user.id:
        raise HTTPException(status_code=403, detail="You can only submit leave for your child.")

    new_leave = LeaveRequest(
        student_id=data.student_id,
        date=data.date,
        reason=data.reason,
        status=LeaveStatus.pending
    )
    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return new_leave


@router.post("/leave/{leave_id}/approve", response_model=LeaveOut)
def approve_leave(leave_id: int, db: Session = Depends(get_db), user=Depends(teacher_required)):
    ensure_leave_enabled(user.school)
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")

    leave.status = LeaveStatus.approved
    db.commit()

    # Notify parent
    if leave.student and leave.student.parent:
        msg = f"✅ Leave approved for {leave.date}.\nReason: {leave.reason}"
        send_whatsapp_message(leave.student.parent.phone, msg)
        send_email(leave.student.parent.email, "Leave Approved", msg)

    return leave

@router.post("/leave/{leave_id}/reject", response_model=LeaveOut)
def reject_leave(leave_id: int, db: Session = Depends(get_db), user=Depends(teacher_required)):
    ensure_leave_enabled(user.school)
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404, detail="Leave not found")

    leave.status = LeaveStatus.rejected
    db.commit()

    # Notify parent
    if leave.student and leave.student.parent:
        msg = f"❌ Leave rejected for {leave.date}.\nReason: {leave.reason}"
        send_whatsapp_message(leave.student.parent.phone, msg)
        send_email(leave.student.parent.email, "Leave Rejected", msg)

    return leave

@router.get("/leave/class/{class_name}", response_model=list[LeaveOut])
def get_class_leaves(class_name: str, db: Session = Depends(get_db), user=Depends(teacher_required)):
    ensure_leave_enabled(user.school)
    students = db.query(Student).filter(Student.class_name == class_name).all()
    student_ids = [s.id for s in students]

    leaves = db.query(LeaveRequest).filter(LeaveRequest.student_id.in_(student_ids)).all()
    return leaves

