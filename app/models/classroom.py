from datetime import datetime

from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Classroom(Base):
    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)  # e.g., "10th A"
    school_id = Column(Integer, ForeignKey("schools.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    school = relationship("School", backref="classrooms")
