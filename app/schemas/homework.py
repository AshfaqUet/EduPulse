from pydantic import BaseModel
from datetime import date

class HomeworkCreate(BaseModel):
    classroom_id: str
    subject: str
    content: str

class HomeworkOut(BaseModel):
    id: int
    class_name: str
    subject: str
    content: str
    date: date

    class Config:
        orm_mode = True

class HomeworkUpdate(BaseModel):
    subject: str
    content: str
