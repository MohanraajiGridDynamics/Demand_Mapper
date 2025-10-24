"""
Matching API endpoints
Runs comprehensive AI matching and writes to Output sheet
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List
from datetime import datetime
from app.database import get_database
from app.services.ai_matcher import AIMatcherService
from app.services.google_sheets import GoogleSheetsService
from app.models.match import MatchResponse

router = APIRouter(prefix="/matching", tags=["matching"])

ai_matcher = AIMatcherService()
sheets_service = GoogleSheetsService()


@router.post("/run")
async def run_comprehensive_matching(threshold: float = 6.0):
    """
    Run comprehensive AI matching between all candidates and demands
    Writes results to database AND Google Sheets Output tab
    """
    db = get_database()
    
    try:
        print("\n" + "="*70)
        print("🚀 STARTING COMPREHENSIVE MATCHING")
        print("="*70)
        
        # Get all candidates from database
        candidates = []
        async for candidate in db.candidates.find():
            candidates.append(candidate)
        
        if not candidates:
            return {
                "message": "No candidates found in database. Please sync from Google Sheets first.",
                "matches_created": 0
            }
        
        # Get all demands from database
        demands = []
        async for demand in db.demands.find():
            demands.append(demand)
        
        if not demands:
            return {
                "message": "No demands found in database. Please sync from Google Sheets first.",
                "matches_created": 0
            }
        
        print(f"📊 Found {len(candidates)} candidates and {len(demands)} demands")
        print(f"🎯 Threshold: {threshold}/10")
        
        # Run AI matching - finds ALL matches (one candidate can match multiple demands)
        matches = ai_matcher.find_all_matches(candidates, demands, threshold)
        
        if not matches:
            print("\n❌ No matches found above threshold")
            return {
                "message": f"No matches found above threshold {threshold}",
                "matches_created": 0
            }
        
        # Clear existing matches
        await db.matches.delete_many({})
        
        # Store matches in database
        print(f"\n💾 Storing {len(matches)} matches in database...")
        matches_created = 0
        for match in matches:
            match["created_at"] = datetime.utcnow()
            await db.matches.insert_one(match)
            matches_created += 1
        
        print(f"✅ Stored {matches_created} matches in database")
        
        # Write to Google Sheets Output tab
        print(f"\n📤 Writing matches to Google Sheets Output tab...")
        db_settings = await db.settings.find_one()
        
        if db_settings and db_settings.get("google_sheet_id"):
            google_sheet_id = db_settings["google_sheet_id"]
            
            if sheets_service.authenticate():
                success = sheets_service.write_to_output(google_sheet_id, matches)
                
                if success:
                    # Mark all matches as synced
                    await db.matches.update_many({}, {"$set": {"synced_to_sheet": True}})
                    print("✅ Successfully written to Output sheet!")
                else:
                    print("⚠️  Failed to write to Output sheet")
            else:
                print("⚠️  Failed to authenticate with Google Sheets")
        else:
            print("⚠️  Google Sheet not configured, skipping Output write")
        
        print("\n" + "="*70)
        print(f"✅ MATCHING COMPLETE - {matches_created} MATCHES CREATED")
        print("="*70 + "\n")
        
        return {
            "message": f"Matching completed successfully! {matches_created} matches created.",
            "candidates_processed": len(candidates),
            "demands_processed": len(demands),
            "matches_created": matches_created,
            "threshold_used": threshold
        }
    
    except Exception as e:
        print(f"\n❌ Error during matching: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Matching failed: {str(e)}")


@router.get("/", response_model=List[MatchResponse])
async def get_all_matches(skip: int = 0, limit: int = 100):
    """Get all matches from database"""
    db = get_database()
    
    matches = []
    cursor = db.matches.find().sort("match_score", -1).skip(skip).limit(limit)
    
    async for match in cursor:
        match["id"] = str(match["_id"])
        matches.append(match)
    
    return matches


@router.delete("/clear")
async def clear_all_matches():
    """Clear all matches from database (useful for testing)"""
    db = get_database()
    result = await db.matches.delete_many({})
    
    return {
        "message": f"Deleted {result.deleted_count} matches",
        "deleted_count": result.deleted_count
    }
