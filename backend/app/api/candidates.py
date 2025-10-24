"""
Candidates API endpoints
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List
from bson import ObjectId
from app.models.candidate import CandidateCreate, CandidateResponse
from app.database import get_database

router = APIRouter(prefix="/candidates", tags=["candidates"])


@router.post("/", response_model=CandidateResponse)
async def create_candidate(candidate: CandidateCreate):
    """Create a new candidate"""
    db = get_database()
    
    candidate_dict = candidate.model_dump()
    result = await db.candidates.insert_one(candidate_dict)
    
    created_candidate = await db.candidates.find_one({"_id": result.inserted_id})
    created_candidate["id"] = str(created_candidate["_id"])
    
    return created_candidate


@router.get("/", response_model=List[CandidateResponse])
async def get_candidates(skip: int = 0, limit: int = 100):
    """Get all candidates"""
    db = get_database()
    
    cursor = db.candidates.find().skip(skip).limit(limit)
    candidates = []
    
    async for candidate in cursor:
        candidate["id"] = str(candidate["_id"])
        candidates.append(candidate)
    
    return candidates


@router.get("/bench", response_model=List[CandidateResponse])
async def get_bench_candidates():
    """Get all candidates on bench (not assigned)"""
    db = get_database()
    
    cursor = db.candidates.find({"availability_status": "bench"})
    candidates = []
    
    async for candidate in cursor:
        candidate["id"] = str(candidate["_id"])
        candidates.append(candidate)
    
    return candidates


@router.get("/{candidate_id}", response_model=CandidateResponse)
async def get_candidate(candidate_id: str):
    """Get a specific candidate"""
    db = get_database()
    
    if not ObjectId.is_valid(candidate_id):
        raise HTTPException(status_code=400, detail="Invalid candidate ID")
    
    candidate = await db.candidates.find_one({"_id": ObjectId(candidate_id)})
    
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    candidate["id"] = str(candidate["_id"])
    return candidate


@router.put("/{candidate_id}", response_model=CandidateResponse)
async def update_candidate(candidate_id: str, candidate_update: CandidateCreate):
    """Update a candidate"""
    db = get_database()
    
    if not ObjectId.is_valid(candidate_id):
        raise HTTPException(status_code=400, detail="Invalid candidate ID")
    
    update_data = candidate_update.model_dump()
    
    result = await db.candidates.update_one(
        {"_id": ObjectId(candidate_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    updated_candidate = await db.candidates.find_one({"_id": ObjectId(candidate_id)})
    updated_candidate["id"] = str(updated_candidate["_id"])
    
    return updated_candidate


@router.delete("/{candidate_id}")
async def delete_candidate(candidate_id: str):
    """Delete a candidate"""
    db = get_database()
    
    if not ObjectId.is_valid(candidate_id):
        raise HTTPException(status_code=400, detail="Invalid candidate ID")
    
    result = await db.candidates.delete_one({"_id": ObjectId(candidate_id)})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    return {"message": "Candidate deleted successfully"}

