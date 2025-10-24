# Quick Start Checklist ✅

## 1. Backend Issue - FIXED ✅
- **Problem**: Naming conflict causing crash
- **Status**: Resolved! Just restart backend
- **Action**: Press Ctrl+C, then `python run.py`

---

## 2. MongoDB Atlas Connection

### Get Connection String:
1. Go to https://cloud.mongodb.com/
2. Click your cluster → "Connect" button
3. Choose "Connect your application"
4. Copy the connection string

### Example Connection String:
```
mongodb+srv://myuser:mypassword@cluster0.abc123.mongodb.net/?retryWrites=true&w=majority
```

### Update .env File:
```bash
nano backend/.env
```

Change this line:
```env
MONGODB_URL=mongodb+srv://YOUR_USERNAME:YOUR_PASSWORD@YOUR_CLUSTER.mongodb.net/
```

**Replace**:
- `YOUR_USERNAME` with your Atlas username
- `YOUR_PASSWORD` with your Atlas password  
- `YOUR_CLUSTER` with your cluster address

Save: Ctrl+X → Y → Enter

---

## 3. View MongoDB Data

### Method 1: MongoDB Atlas Web UI (Easiest!)
1. Go to https://cloud.mongodb.com/
2. Click your cluster
3. Click "Browse Collections"
4. See your data:
   - `project_assigner` (database)
     - `candidates` (your candidates)
     - `demands` (your demands)
     - `matches` (AI matches)
     - `settings` (sheet URLs)

### Method 2: MongoDB Compass (Desktop App)
1. Download: https://www.mongodb.com/try/download/compass
2. Install and open
3. Paste your connection string
4. Connect and browse visually

### Method 3: Command Line
```bash
# Install MongoDB Shell
brew install mongosh

# Connect (use your connection string)
mongosh "mongodb+srv://user:pass@cluster.mongodb.net/"

# View data
use project_assigner
show collections
db.candidates.find().pretty()
```

---

## 4. Google Sheets Credentials

### Quick Setup:
1. **Create Google Cloud Project**
   - Go to: https://console.cloud.google.com/
   - Click "New Project"
   - Name: "Project Assigner"

2. **Enable Google Sheets API**
   - Go to: APIs & Services → Library
   - Search: "Google Sheets API"
   - Click "Enable"

3. **Create Service Account**
   - Go to: APIs & Services → Credentials
   - Click "Create Credentials" → "Service Account"
   - Name: "project-assigner-service"
   - Click "Create and Continue" → "Done"

4. **Download Credentials**
   - Click on the service account
   - Go to "Keys" tab
   - Click "Add Key" → "Create new key" → JSON
   - Save as: `backend/credentials.json`

5. **Share Your Google Sheets**
   - Open `credentials.json`
   - Copy the `client_email` (looks like: xxx@xxx.iam.gserviceaccount.com)
   - Open your Google Sheets
   - Click "Share"
   - Paste the email
   - Set to "Viewer"
   - Click "Share"
   - Do this for BOTH sheets (candidates and demands)

---

## 5. Configure in UI

1. **Start Backend & Frontend**
   ```bash
   # Terminal 1
   cd backend
   source venv/bin/activate
   python run.py
   
   # Terminal 2
   cd frontend
   npm run dev
   ```

2. **Open Browser**: http://localhost:3000

3. **Go to Settings**
   - Click "Settings" in sidebar
   - Paste your Google Sheets URLs
   - Click "Save Settings"

4. **Sync Data**
   - Click "Sync Data" in sidebar
   - Click "Sync All Data"
   - Wait for success message

5. **Run Matching**
   - Click "Matches" in sidebar
   - Click "Run Matching"
   - View results!

---

## 6. Google Sheets Format

### Candidates Sheet (Sheet1)

| Name | Email | CV | Discipline | Grade | Location | Skills | Experience |
|------|-------|-----|-----------|-------|----------|--------|------------|
| John Doe | john@email.com | Python dev with 5 years... | Engineering | Senior | New York | Python,React,AWS | 5 |

### Demands Sheet (Sheet1)

| Account | Delivery Manager | Project | JD | Location | Required Skills | Discipline | Grade | Positions |
|---------|------------------|---------|-----|----------|----------------|------------|-------|-----------|
| Acme | Jane Smith | Web App | Need Python... | New York | Python,FastAPI | Engineering | Senior | 2 |

**Note**: Account and Delivery Manager are automatically hidden from AI!

---

## 7. Troubleshooting

### UI loads forever
- ✅ Fixed! Restart backend with: `python run.py`
- Check both backend and frontend are running
- Check browser console (F12) for errors

### Backend won't start
- Check MongoDB is connected (Atlas or local)
- Check .env file exists and has correct values
- Check credentials.json exists for Google Sheets

### "Failed to load dashboard data"
- ✅ Fixed! Just restart backend
- Make sure backend is running on port 8000
- Check: http://localhost:8000/health

### Can't sync from Google Sheets
- Check credentials.json exists in backend folder
- Check sheets are shared with service account email
- Check sheet URLs are saved in Settings page

---

## 8. Verify Everything Works

```bash
# Check MongoDB connection
curl http://localhost:8000/health
# Should return: {"status":"healthy"}

# Check API
curl http://localhost:8000/
# Should return welcome message

# Check frontend
open http://localhost:3000
# Should load dashboard
```

---

## Summary

✅ **Issue Fixed**: Naming conflict resolved  
📊 **MongoDB**: Use Atlas Web UI to view data  
🔑 **Google Sheets**: Create service account, download JSON, share sheets  
⚙️ **UI Settings**: Paste sheet URLs, sync, run matching  

**Read full guides**:
- `MONGODB_SETUP.md` - Complete MongoDB guide
- `GOOGLE_SHEETS_CREDENTIALS.md` - Complete Google Sheets guide

---

**You're ready to go! 🚀**
