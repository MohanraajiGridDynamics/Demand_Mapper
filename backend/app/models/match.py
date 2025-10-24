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


class MatchBase(BaseModel):
    demand_id: str  # The ID from demand sheet
    candidate_name: str
    candidate_db_id: str  # MongoDB ID for reference
    match_score: float  # 0-10
    candidate_summary_to_dm: str  # AI-generated summary for DM
    candidate_preparation_summary: str  # AI-generated preparation tips
    
    # Component scores for reference
    work_profile_score: float = 0.0
    specialization_score: float = 0.0
    discipline_score: float = 0.0
    grade_score: float = 0.0
    location_score: float = 0.0
    technical_skills_score: float = 0.0
    non_technical_skills_score: float = 0.0
    
    # Status
    synced_to_sheet: bool = False
    
    
class MatchCreate(MatchBase):
    pass


class MatchInDB(MatchBase):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class MatchResponse(MatchBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True
