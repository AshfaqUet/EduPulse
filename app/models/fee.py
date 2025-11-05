from sqlalchemy import Column, Integer, String, Date, Enum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime
import enum

class FeeStatus(str, enum.Enum):
    unpaid = "unpaid"
    paid = "paid"

class Fee(Base):
    __tablename__ = "fees"

    id = Column(Integer, primary_key=True, index=True)
    month = Column(String, index=True)  # e.g. "2025-07"
    amount = Column(Integer)
    status = Column(Enum(FeeStatus), default="unpaid")
    paid_on = Column(DateTime, nullable=True)


    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)

    student = relationship("Student", backref="fees")


