from datetime import datetime, timedelta, date, timezone
from sqlalchemy.orm import Session

from app.models import Attendance, LeaveRequest, SchoolSetting, Homework, Fee, Student, User, Classroom, School
from app.db.session import SessionLocal
from app.core.security import get_password_hash
from app.models.user import UserRole
from app.schemas.fee import FeeStatus
from app.schemas.leave import LeaveStatus

db: Session = SessionLocal()

def seed():
    print("🔁 Deleting existing data...")
    db.query(Homework).delete()
    db.query(Fee).delete()
    db.query(Attendance).delete()
    db.query(LeaveRequest).delete()
    db.query(Student).delete()
    db.query(User).delete()
    db.query(Classroom).delete()
    db.query(SchoolSetting).delete()
    db.query(School).delete()

    print("➕ Seeding schools...")
    schools_data = [
        {"name": "Green Valley School", "email": "info@gvs.com", "phone": "123456789"},
        {"name": "Bright Future Academy", "email": "admin@bfa.com", "phone": "987654321"},
    ]
    schools = {s["name"]: School(**s) for s in schools_data}
    db.add_all(schools.values())
    db.commit()

    print("➕ Seeding classrooms...")
    classrooms_data = [
        {"name": "Grade 5 - A", "school": "Green Valley School"},
        {"name": "Grade 6 - B", "school": "Green Valley School"},
        {"name": "Grade 7 - C", "school": "Bright Future Academy"},
    ]
    classrooms = {}
    for c in classrooms_data:
        classroom = Classroom(name=c["name"], school_id=schools[c["school"]].id)
        classrooms[c["name"]] = classroom
    db.add_all(classrooms.values())
    db.commit()

    print("➕ Seeding users (parents, teachers, admins)...")
    users_data = [
        {"full_name": "parent_khan", "role": UserRole.PARENT, "password": "pass"},
        {"full_name": "parent_ahmad", "role": UserRole.PARENT, "password": "pass"},
        {"full_name": "teacher_ali", "role": UserRole.TEACHER, "school": "Green Valley School", "password": "pass"},
        {"full_name": "teacher_sara", "role": UserRole.TEACHER, "school": "Bright Future Academy", "password": "pass"},
        {"full_name": "admin_gvs", "role": UserRole.ADMIN, "school": "Green Valley School", "password": "pass"},
    ]
    users = {}
    for u in users_data:
        user = User(
            full_name=u["full_name"],
            role=u["role"],
            hashed_password=get_password_hash(u["password"]),
            school_id=schools[u["school"]].id if u.get("school") else None,
        )
        users[u["full_name"]] = user
    db.add_all(users.values())
    db.commit()

    print("➕ Seeding students...")
    students_data = [
        {"name": "Ali Khan", "school": "Green Valley School", "classroom": "Grade 5 - A", "parent": "parent_khan"},
        {"name": "Sara Ahmad", "school": "Green Valley School", "classroom": "Grade 6 - B", "parent": "parent_ahmad"},
        {"name": "John Doe", "school": "Bright Future Academy", "classroom": "Grade 7 - C", "parent": "parent_khan"},
    ]
    students = {}
    for s in students_data:
        student = Student(
            name=s["name"],
            school_id=schools[s["school"]].id,
            classroom_id=classrooms[s["classroom"]].id,
            parent_id=users[s["parent"]].id
        )
        students[s["name"]] = student
    db.add_all(students.values())
    db.commit()

    print("➕ Seeding fees...")
    fees_data = [
        {
            "student": "Ali Khan",
            "month": "2025-07",
            "amount": 2500,
            "status": FeeStatus.unpaid,
            "paid_on": None
        },
        {
            "student": "Sara Ahmad",
            "month": "2025-06",
            "amount": 3000,
            "status": FeeStatus.paid,
            "paid_on": datetime.now() - timedelta(days=4)
        }
    ]

    fees = []
    for f in fees_data:
        fees.append(
            Fee(
                student_id=students[f["student"]].id,
                month=f["month"],
                amount=f["amount"],
                status=f["status"],
                paid_on=f["paid_on"]
            )
        )
    db.add_all(fees)
    db.commit()

    print("➕ Seeding homework...")
    homework_data = [
        {
            "classroom": "Grade 5 - A",
            "subject": "Math",
            "content": "Complete Chapter 3 and do Exercise 3.1 and 3.2",
            "days_ago": 0,
            "teacher": "teacher_ali"
        },
        {
            "classroom": "Grade 6 - B",
            "subject": "Science",
            "content": "Read pages 45–60 and prepare notes for a short quiz",
            "days_ago": 1,
            "teacher": "teacher_ali"
        }
    ]

    homework = []
    for hw in homework_data:
        homework.append(
            Homework(
                classroom_id=classrooms[hw["classroom"]].id,
                subject=hw["subject"],
                content=hw["content"],
                date=datetime.now().date() - timedelta(days=hw["days_ago"]),
                created_by_id=users[hw["teacher"]].id
            )
        )
    db.add_all(homework)
    db.commit()

    print("➕ Seeding attendance...")
    attendance_data = [
        {"student": "Ali Khan", "date": date.today(), "is_present": True},
        {"student": "Ali Khan", "date": date.today() - timedelta(days=1), "is_present": False},
        {"student": "Sara Ahmad", "date": date.today(), "is_present": True},
        {"student": "Sara Ahmad", "date": date.today() - timedelta(days=1), "is_present": True},
        {"student": "John Doe", "date": date.today(), "is_present": False},
    ]

    attendances = [
        Attendance(
            student_id=students[a["student"]].id,
            date=a["date"],
            is_present=a["is_present"]
        )
        for a in attendance_data
    ]

    db.add_all(attendances)
    db.commit()
    print("✅ Attendance records seeded.")

    print("➕ Seeding leave requests...")
    leave_data = [
        {
            "student": "Ali Khan",
            "reason": "Fever",
            "start_date": date.today() - timedelta(days=3),
            "end_date": date.today() - timedelta(days=2),
            "status": LeaveStatus.approved
        },
        {
            "student": "John Doe",
            "reason": "Family Event",
            "start_date": date.today(),
            "end_date": date.today() + timedelta(days=1),
            "status": LeaveStatus.pending
        }
    ]

    leave_requests = []
    for l in leave_data:
        leave_requests.append(
            LeaveRequest(
                student_id=students[l["student"]].id,
                reason=l["reason"],
                status=l["status"],
                date=date.today(),  # leave submission date (could use l["start_date"] too)
                submitted_on=datetime.now(tz=timezone.utc),
                start_date=l["start_date"],
                end_date=l["end_date"],
                num_of_days=(l["end_date"] - l["start_date"]).days + 1
            )
        )

    db.add_all(leave_requests)
    db.commit()
    print("✅ Leave requests seeded.")

    print("⚙️  Seeding school settings...")
    school_settings = [
        SchoolSetting(
            school_id=schools["Green Valley School"].id,
            homework_enabled=True,
            attendance_enabled=True,
            fee_module_enabled=True,
            leave_enabled=True,
            result_enabled=False,
            photo_gallery_enabled=True
        ),
        SchoolSetting(
            school_id=schools["Bright Future Academy"].id,
            homework_enabled=True,
            attendance_enabled=False,
            fee_module_enabled=True,
            leave_enabled=False,
            result_enabled=True,
            photo_gallery_enabled=False
        )
    ]

    db.add_all(school_settings)
    db.commit()
    print("✅ School settings seeded.")

    print("✅ Database seeded successfully!")

if __name__ == "__main__":
    seed()
