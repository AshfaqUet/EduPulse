from pydantic import BaseModel
from datetime import date, datetime
from enum import Enum

class LeaveStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class LeaveCreate(BaseModel):
    student_id: int
    date: date
    reason: str

class LeaveOut(BaseModel):
    id: int
    student_id: int
    date: date
    reason: str
    status: LeaveStatus
    submitted_on: datetime

    class Config:
        orm_mode = True
