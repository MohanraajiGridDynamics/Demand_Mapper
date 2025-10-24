from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from bson import ObjectId


class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema):
        field_schema.update(type="string")


class SettingsBase(BaseModel):
    google_sheet_url: Optional[str] = None  # Single sheet with multiple tabs
    google_sheet_id: Optional[str] = None
    match_threshold: float = 6.0


class SettingsUpdate(SettingsBase):
    pass


class SettingsInDB(SettingsBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class SettingsResponse(SettingsBase):
    id: str
    updated_at: datetime
    
    class Config:
        from_attributes = True

