# 📁 models/user.py
import enum

from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class UserRole(str, enum.Enum):
    PARENT = "parent"
    TEACHER = "teacher"
    ADMIN = "admin"
    SUPERADMIN = "superadmin"

class User(Base):  # Staff/Parent
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    email = Column(String, unique=True, index=True)
    phone = Column(String, unique=True)
    role = Column(Enum(UserRole), default=UserRole.PARENT, nullable=False)
    hashed_password = Column(String)

    school_id = Column(Integer, ForeignKey("schools.id"), nullable=True)

    school = relationship("School", backref="users")

