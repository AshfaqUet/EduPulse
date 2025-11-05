from sqlalchemy import Column, Integer, Date, ForeignKey, Boolean
from sqlalchemy.orm import relationship

from app.db.base import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date)
    is_present = Column(Boolean, default=True)

    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)

    student = relationship("Student", backref="attendances")


