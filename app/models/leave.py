from sqlalchemy import Column, Integer, Date, Enum, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime
import enum

class LeaveStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date)
    reason = Column(String)
    status = Column(Enum(LeaveStatus), default="pending")
    submitted_on = Column(DateTime, default=datetime.utcnow)

    start_date = Column(Date)
    end_date = Column(Date)
    num_of_days = Column(Integer, default=1)


    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)

    student = relationship("Student", backref="leave_requests")

