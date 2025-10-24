"""
Demands API endpoints
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List
from bson import ObjectId
from app.models.demand import DemandCreate, DemandResponse
from app.database import get_database

router = APIRouter(prefix="/demands", tags=["demands"])


@router.post("/", response_model=DemandResponse)
async def create_demand(demand: DemandCreate):
    """Create a new demand"""
    db = get_database()
    
    demand_dict = demand.model_dump()
    result = await db.demands.insert_one(demand_dict)
    
    created_demand = await db.demands.find_one({"_id": result.inserted_id})
    created_demand["id"] = str(created_demand["_id"])
    
    return created_demand


@router.get("/", response_model=List[DemandResponse])
async def get_demands(skip: int = 0, limit: int = 100):
    """Get all demands"""
    db = get_database()
    
    cursor = db.demands.find().skip(skip).limit(limit)
    demands = []
    
    async for demand in cursor:
        demand["id"] = str(demand["_id"])
        demands.append(demand)
    
    return demands


@router.get("/open", response_model=List[DemandResponse])
async def get_open_demands():
    """Get all open demands"""
    db = get_database()
    
    cursor = db.demands.find({"status": "open"})
    demands = []
    
    async for demand in cursor:
        demand["id"] = str(demand["_id"])
        demands.append(demand)
    
    return demands


@router.get("/{demand_id}", response_model=DemandResponse)
async def get_demand(demand_id: str):
    """Get a specific demand"""
    db = get_database()
    
    if not ObjectId.is_valid(demand_id):
        raise HTTPException(status_code=400, detail="Invalid demand ID")
    
    demand = await db.demands.find_one({"_id": ObjectId(demand_id)})
    
    if not demand:
        raise HTTPException(status_code=404, detail="Demand not found")
    
    demand["id"] = str(demand["_id"])
    return demand


@router.put("/{demand_id}", response_model=DemandResponse)
async def update_demand(demand_id: str, demand_update: DemandCreate):
    """Update a demand"""
    db = get_database()
    
    if not ObjectId.is_valid(demand_id):
        raise HTTPException(status_code=400, detail="Invalid demand ID")
    
    update_data = demand_update.model_dump()
    
    result = await db.demands.update_one(
        {"_id": ObjectId(demand_id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Demand not found")
    
    updated_demand = await db.demands.find_one({"_id": ObjectId(demand_id)})
    updated_demand["id"] = str(updated_demand["_id"])
    
    return updated_demand


@router.delete("/{demand_id}")
async def delete_demand(demand_id: str):
    """Delete a demand"""
    db = get_database()
    
    if not ObjectId.is_valid(demand_id):
        raise HTTPException(status_code=400, detail="Invalid demand ID")
    
    result = await db.demands.delete_one({"_id": ObjectId(demand_id)})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Demand not found")
    
    return {"message": "Demand deleted successfully"}

