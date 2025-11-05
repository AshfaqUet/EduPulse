from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.auth import teacher_required
from app.models.classroom import Classroom
from app.schemas.homework import HomeworkCreate, HomeworkOut
from app.db.session import get_db
from app.models.homework import Homework
from app.models.student import Student
from app.services.feature_guard import ensure_homework_enabled
from app.services.notifications import send_whatsapp_message, send_email
from app.models.homework import Homework
from app.schemas.homework import HomeworkUpdate
from fastapi import Path
from app.tasks.notifications import send_homework_notifications

router = APIRouter()



@router.post("/homework/", response_model=HomeworkOut)
def submit_homework(
        hw: HomeworkCreate,
        db: Session = Depends(get_db),
        current_user=Depends(teacher_required),
):
    ensure_homework_enabled(current_user.school)
    # Save homework
    new_hw = Homework(
        classroom_id=hw.classroom_id,
        subject=hw.subject,
        content=hw.content,
        created_by_id=current_user.id
    )
    db.add(new_hw)
    db.commit()
    db.refresh(new_hw)

    # Get students in class
    students = db.query(Student).filter(Student.classroom_id == hw.classroom_id).all()

    # Collect contacts of parents
    student_contacts = []
    for student in students:
        if student.parent:
            student_contacts.append({
                "phone": student.parent.phone,
                "email": student.parent.email
            })

    # Prepare message
    message = (
        f"📚 Homework Update for Class {hw.class_name}\n"
        f"Subject: {hw.subject}\n{hw.content}"
    )

    # Trigger background task
    send_homework_notifications.delay(student_contacts, message)

    return new_hw



@router.get("/homework/school/{school_id}/class/{classroom_id}", response_model=list[HomeworkOut])
def list_homework(school_id:str, classroom_id: str, db: Session = Depends(get_db)):
    return db.query(Homework).filter(Homework.classroom_id == classroom_id).join(Classroom).filter_by(
        Classroom.schoold_id==school_id).order_by(Homework.date.desc()).all()


@router.put("/homework/{homework_id}", response_model=HomeworkOut)
def update_homework(
    homework_id: int = Path(...),
    hw_update: HomeworkUpdate = Depends(),
    db: Session = Depends(get_db),
    current_user = Depends(teacher_required),
):
    ensure_homework_enabled(current_user.school)
    hw = db.query(Homework).filter(Homework.id == homework_id).first()
    if not hw:
        raise HTTPException(status_code=404, detail="Homework not found")
    if hw.created_by_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to edit this homework")

    hw.subject = hw_update.subject
    hw.content = hw_update.content
    db.commit()
    db.refresh(hw)
    return hw

@router.delete("/homework/{homework_id}")
def delete_homework(
    homework_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(teacher_required),
):
    ensure_homework_enabled(current_user.school)
    hw = db.query(Homework).filter(Homework.id == homework_id).first()
    if not hw:
        raise HTTPException(status_code=404, detail="Homework not found")
    if hw.created_by_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this homework")

    db.delete(hw)
    db.commit()
    return {"message": "Homework deleted"}

