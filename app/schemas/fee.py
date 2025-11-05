from pydantic import BaseModel
from enum import Enum
from datetime import datetime

class FeeStatus(str, Enum):
    unpaid = "unpaid"
    paid = "paid"

class FeeCreate(BaseModel):
    student_id: int
    month: str  # e.g. "2025-07"
    amount: int

class FeeUpdate(BaseModel):
    status: FeeStatus

class FeeOut(BaseModel):
    id: int
    student_id: int
    month: str
    amount: int
    status: FeeStatus
    paid_on: datetime | None = None

    class Config:
        orm_mode = True
