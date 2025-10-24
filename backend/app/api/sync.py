"""
Google Sheets Sync API endpoints
Syncs from Bench and Demand tabs in a single sheet
"""

from fastapi import APIRouter, HTTPException
from app.services.google_sheets import GoogleSheetsService
from app.database import get_database
from datetime import datetime

router = APIRouter(prefix="/sync", tags=["sync"])

sheets_service = GoogleSheetsService()


@router.post("/all")
async def sync_all_from_sheets():
    """Sync both candidates and demands from Google Sheets (Bench and Demand tabs)"""
    try:
        # Get sheet ID from database settings
        db = get_database()
        db_settings = await db.settings.find_one()
        
        google_sheet_id = None
        if db_settings and db_settings.get("google_sheet_id"):
            google_sheet_id = db_settings["google_sheet_id"]
        
        if not google_sheet_id:
            raise HTTPException(
                status_code=400,
                detail="Google Sheet not configured. Please configure in Settings."
            )
        
        # Authenticate
        if not sheets_service.authenticate():
            raise HTTPException(
                status_code=500,
                detail="Failed to authenticate with Google Sheets"
            )
        
        # Parse candidates from Bench tab
        print("\n" + "="*60)
        print("📥 SYNCING CANDIDATES FROM BENCH TAB")
        print("="*60)
        candidates = sheets_service.parse_candidates_from_bench(google_sheet_id)
        
        if not candidates:
            candidates_synced = 0
        else:
            # Insert or update candidates in database
            candidates_synced = 0
            for candidate in candidates:
                # Check if candidate exists by name
                existing = await db.candidates.find_one({"name": candidate["name"]})
                
                if existing:
                    # Update existing
                    candidate["updated_at"] = datetime.utcnow()
                    await db.candidates.update_one(
                        {"_id": existing["_id"]},
                        {"$set": candidate}
                    )
                else:
                    # Insert new
                    candidate["created_at"] = datetime.utcnow()
                    candidate["updated_at"] = datetime.utcnow()
                    await db.candidates.insert_one(candidate)
                
                candidates_synced += 1
        
        # Parse demands from Demand tab
        print("\n" + "="*60)
        print("📥 SYNCING DEMANDS FROM DEMAND TAB")
        print("="*60)
        demands = sheets_service.parse_demands_from_demand(google_sheet_id)
        
        if not demands:
            demands_synced = 0
        else:
            # Insert or update demands in database
            demands_synced = 0
            for demand in demands:
                # Check if demand exists by demand_id
                existing = await db.demands.find_one({"demand_id": demand["demand_id"]})
                
                if existing:
                    # Update existing
                    demand["updated_at"] = datetime.utcnow()
                    await db.demands.update_one(
                        {"_id": existing["_id"]},
                        {"$set": demand}
                    )
                else:
                    # Insert new
                    demand["created_at"] = datetime.utcnow()
                    demand["updated_at"] = datetime.utcnow()
                    await db.demands.insert_one(demand)
                
                demands_synced += 1
        
        print("\n" + "="*60)
        print(f"✅ SYNC COMPLETE")
        print(f"   Candidates: {candidates_synced}")
        print(f"   Demands: {demands_synced}")
        print("="*60 + "\n")
        
        return {
            "message": "Full sync completed successfully",
            "candidates_synced": candidates_synced,
            "demands_synced": demands_synced
        }
    
    except Exception as e:
        print(f"❌ Sync failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Sync failed: {str(e)}")
