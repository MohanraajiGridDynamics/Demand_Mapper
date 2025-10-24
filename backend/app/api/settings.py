"""
Settings API endpoints
Handles single Google Sheet configuration
"""

from fastapi import APIRouter, HTTPException
from typing import Optional
import re
from app.models.settings import SettingsUpdate, SettingsResponse
from app.database import get_database
from datetime import datetime

router = APIRouter(prefix="/settings", tags=["settings"])


def extract_sheet_id(url: str) -> Optional[str]:
    """Extract sheet ID from Google Sheets URL"""
    if not url:
        return None
    
    # Pattern: https://docs.google.com/spreadsheets/d/SHEET_ID/edit...
    pattern = r'/spreadsheets/d/([a-zA-Z0-9-_]+)'
    match = re.search(pattern, url)
    
    if match:
        return match.group(1)
    
    # If it's already just an ID (no URL), return it
    if re.match(r'^[a-zA-Z0-9-_]+$', url):
        return url
    
    return None


@router.get("/", response_model=SettingsResponse)
async def get_settings():
    """Get current settings"""
    db = get_database()
    
    settings = await db.settings.find_one()
    
    if not settings:
        # Create default settings
        default_settings = {
            "google_sheet_url": "",
            "google_sheet_id": "",
            "match_threshold": 6.0,
            "updated_at": datetime.utcnow()
        }
        result = await db.settings.insert_one(default_settings)
        settings = await db.settings.find_one({"_id": result.inserted_id})
    
    settings["id"] = str(settings["_id"])
    return settings


@router.put("/", response_model=SettingsResponse)
async def update_settings(settings_update: SettingsUpdate):
    """Update settings with single Google Sheet URL"""
    db = get_database()
    
    update_data = settings_update.model_dump(exclude_unset=True)
    
    # Extract sheet ID from URL if provided
    if settings_update.google_sheet_url:
        sheet_id = extract_sheet_id(settings_update.google_sheet_url)
        if sheet_id:
            update_data["google_sheet_id"] = sheet_id
            print(f"✅ Extracted sheet ID: {sheet_id}")
        else:
            raise HTTPException(
                status_code=400,
                detail="Invalid Google Sheets URL. Please provide a valid Google Sheets URL."
            )
    
    update_data["updated_at"] = datetime.utcnow()
    
    # Get existing settings
    existing = await db.settings.find_one()
    
    if existing:
        # Update existing
        await db.settings.update_one(
            {"_id": existing["_id"]},
            {"$set": update_data}
        )
        updated = await db.settings.find_one({"_id": existing["_id"]})
    else:
        # Create new
        result = await db.settings.insert_one(update_data)
        updated = await db.settings.find_one({"_id": result.inserted_id})
    
    updated["id"] = str(updated["_id"])
    return updated
