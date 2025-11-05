from sqlalchemy import Boolean, Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

from app.db.base import Base


class SchoolSetting(Base):
    __tablename__ = "school_settings"

    id = Column(Integer, primary_key=True, index=True)
    school_id = Column(Integer, ForeignKey("schools.id"), unique=True)

    homework_enabled = Column(Boolean, default=True)
    attendance_enabled = Column(Boolean, default=True)
    fee_module_enabled = Column(Boolean, default=True)
    leave_enabled = Column(Boolean, default=True)
    result_enabled = Column(Boolean, default=True)
    photo_gallery_enabled = Column(Boolean, default=True)

    school = relationship("School", back_populates="settings")
