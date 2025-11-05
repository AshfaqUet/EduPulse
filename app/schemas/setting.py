from pydantic import BaseModel

class SchoolSettingOut(BaseModel):
    homework_enabled: bool
    attendance_enabled: bool
    fee_module_enabled: bool
    leave_enabled: bool
    result_enabled: bool
    photo_gallery_enabled: bool

    class Config:
        orm_mode = True

from typing import Optional

class SchoolSettingUpdate(BaseModel):
    homework_enabled: Optional[bool]
    attendance_enabled: Optional[bool]
    fee_module_enabled: Optional[bool]
    leave_enabled: Optional[bool]
    result_enabled: Optional[bool]
    photo_gallery_enabled: Optional[bool]
