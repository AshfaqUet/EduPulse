from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import date
from app.db.base import Base


class Homework(Base):
    __tablename__ = "homework"
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    content = Column(Text)
    date = Column(Date, default=date.today)
    created_by_id = Column(Integer, ForeignKey("users.id"))

    created_by = relationship("User")

    classroom_id = Column(Integer, ForeignKey("classrooms.id"), nullable=False)

    classroom = relationship("Classroom", backref="homeworks")
