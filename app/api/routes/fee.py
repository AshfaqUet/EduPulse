from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.dependencies.auth import admin_required
from app.models.fee import Fee, FeeStatus
from app.models.student import Student
from app.schemas.fee import FeeCreate, FeeOut
from app.services.feature_guard import ensure_fee_module_enabled
from app.services.notifications import send_whatsapp_message, send_email
from datetime import datetime

router = APIRouter()

@router.post("/fee/", response_model=FeeOut)
def create_fee_record(
    data: FeeCreate,
    db: Session = Depends(get_db),
    admin=Depends(admin_required),
):
    ensure_fee_module_enabled(admin.school)
    fee = db.query(Fee).filter(
        student_id = data.student_id,
        month = data.month
    ).first()

    if fee:
        raise HTTPException(status_code=400, detail="Fee already exists for this month")

    new_fee = Fee(
        student_id=data.student_id,
        month=data.month,
        amount=data.amount,
        status=FeeStatus.unpaid,
    )
    db.add(new_fee)
    db.commit()
    db.refresh(new_fee)
    return new_fee


@router.post("/fee/{fee_id}/pay", response_model=FeeOut)
def mark_fee_paid(
    fee_id: int,
    db: Session = Depends(get_db),
    admin=Depends(admin_required),
):
    ensure_fee_module_enabled(admin.school)
    fee = db.query(Fee).filter(id = fee_id).first()
    if not fee:
        raise HTTPException(status_code=404, detail="Fee not found")

    fee.status = FeeStatus.paid
    fee.paid_on = datetime.utcnow()
    db.commit()
    db.refresh(fee)

    # Notify parent
    student = fee.student
    if student.parent:
        message = (
            f"✅ Fee Received\n"
            f"{student.name}'s fee of Rs. {fee.amount} for {fee.month} has been received.\n"
            f"- School"
        )
        send_whatsapp_message(student.parent.phone, message)
        send_email(student.parent.email, "Fee Received", message)

    return fee


@router.get("/fee/unpaid/{month}", response_model=list[FeeOut])
def list_unpaid_fees_by_class(
    month: str,
    class_name: str,
    db: Session = Depends(get_db),
    admin=Depends(admin_required)
):
    ensure_fee_module_enabled(admin.school)
    fees = (
        db.query(Fee)
        .join(Fee.student)
        .filter(
            Fee.month == month,
            Fee.status == FeeStatus.unpaid,
            Student.class_name == class_name
        )
        .all()
    )
    return fees


from app.tasks.notifications import send_fee_reminders_async


@router.post("/fee/reminder/{month}")
def send_fee_reminders(month: str, db: Session = Depends(get_db), admin=Depends(admin_required)):
    ensure_fee_module_enabled(admin.school)
    fees = db.query(Fee).filter(Fee.month == month, Fee.status == FeeStatus.unpaid).all()

    reminders = []
    for fee in fees:
        student = fee.student
        if student.parent:
            reminders.append({
                "phone": student.parent.phone,
                "email": student.parent.email,
                "amount": fee.amount
            })

    # Launch async task
    send_fee_reminders_async.delay(reminders, month)

    return {"message": f"Reminders scheduled for {len(reminders)} parents."}

