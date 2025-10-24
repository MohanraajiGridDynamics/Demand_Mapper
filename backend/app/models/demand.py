from pydantic import BaseModel, Field
from typing import Optional, List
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


class DemandBase(BaseModel):
    demand_id: str  # From Id column
    confidence_level: Optional[str] = None
    work_profile: str
    specialization: str
    discipline: str
    grades: str  # Can be multiple grades
    risk_status: Optional[str] = None
    location: str
    requirements: Optional[str] = None
    comment: Optional[str] = None
    technical_skills: Optional[str] = None
    non_technical_skills: Optional[str] = None
    english_level: Optional[str] = None
    practice: Optional[str] = None
    
    
class DemandCreate(DemandBase):
    pass


class DemandInDB(DemandBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class DemandResponse(DemandBase):
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
