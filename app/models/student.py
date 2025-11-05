# 📁 models/student.py

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    class_name = Column(String)
    parent_id = Column(Integer, ForeignKey("users.id"))
    parent = relationship("User")

    school_id = Column(Integer, ForeignKey("schools.id"), nullable=False)
    classroom_id = Column(Integer, ForeignKey("classrooms.id"), nullable=False)

    school = relationship("School", backref="students")
    classroom = relationship("Classroom", backref="students")
