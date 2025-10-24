from motor.motor_asyncio import AsyncIOMotorClient
from app.config import get_settings
import ssl
import certifi

settings = get_settings()

class Database:
    client: AsyncIOMotorClient = None
    
db = Database()

async def connect_to_mongo():
    """Connect to MongoDB - Python 3.13 has known SSL issues with MongoDB Atlas"""
    import sys
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    
    mongodb_url = settings.mongodb_url
    
    # Try connection with relaxed SSL for Python 3.13
    if "?" in mongodb_url:
        if "tls=" not in mongodb_url.lower():
            mongodb_url += "&tls=true&tlsAllowInvalidCertificates=true"
    else:
        mongodb_url += "?tls=true&tlsAllowInvalidCertificates=true"
    
    db.client = AsyncIOMotorClient(
        mongodb_url,
        serverSelectionTimeoutMS=5000,
        connectTimeoutMS=5000
    )
    
    # Test connection - don't crash on Python 3.13 SSL issues
    try:
        await db.client.admin.command('ping')
        print(f"✅ Connected to MongoDB successfully (Python {python_version})")
    except Exception as e:
        error_msg = str(e)
        if "SSL" in error_msg or "TLS" in error_msg:
            print(f"\n{'='*80}")
            print(f"⚠️  PYTHON {python_version} + MONGODB ATLAS SSL COMPATIBILITY ISSUE")
            print(f"{'='*80}")
            print(f"Python 3.13 has TLS changes that are incompatible with MongoDB Atlas.")
            print(f"\nQUICK FIX OPTIONS:")
            print(f"1. Use Python 3.12: pyenv install 3.12 && pyenv local 3.12")
            print(f"2. Update MongoDB connection string (contact MongoDB support)")
            print(f"3. Use local MongoDB: mongodb://localhost:27017")
            print(f"\nFor now, app will start but database operations will fail.")
            print(f"{'='*80}\n")
        else:
            print(f"❌ MongoDB connection error: {e}")
        
        # Don't raise - allow app to start for debugging
        # raise

async def close_mongo_connection():
    """Close MongoDB connection"""
    db.client.close()
    print("Closed MongoDB connection")

def get_database():
    """Get database instance"""
    return db.client[settings.database_name]

