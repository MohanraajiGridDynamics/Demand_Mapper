# Quick Start Guide - 5 Minutes to Running

## Prerequisites Checklist

- [ ] Python 3.9-3.13 installed (including 3.13!)
- [ ] Node.js 18+ installed
- [ ] MongoDB installed and running
- [ ] Google Sheets with data prepared
- [ ] OpenAI or Anthropic API key
- [ ] Gmail account for email notifications

## Fast Setup (Copy & Paste)

### 1. Backend Setup (2 minutes)

```bash
# Navigate and setup
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Create environment file
cp .env.example .env
```

**Edit `.env` file** - Add your keys:
```env
OPENAI_API_KEY=sk-your_key_here
CANDIDATE_SHEET_ID=your_sheet_id
DEMAND_SHEET_ID=your_sheet_id
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
EMAIL_FROM=your_email@gmail.com
```

### 2. Frontend Setup (1 minute)

```bash
# New terminal
cd frontend
npm install
```

### 3. Google Sheets Setup (1 minute)

1. Download credentials from Google Cloud Console
2. Save as `backend/credentials.json`
3. Share your sheets with the service account email

### 4. Start Everything (1 minute)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python run.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 5. Use the App

1. Open http://localhost:3000
2. Go to **Sync Data** → Click **Sync All Data**
3. Go to **Matches** → Click **Run Matching**
4. Done! View results on Dashboard

## Google Sheets Format

### Candidates Sheet
```
Name | Email | CV | Discipline | Grade | Location | Skills | Experience
```

### Demands Sheet
```
Account | Delivery Manager | Project | JD | Location | Required Skills | Discipline | Grade | Positions
```

## Troubleshooting

**Backend won't start?**
```bash
# Check Python version
python --version  # Should be 3.9-3.13 (including 3.13!)

# Check MongoDB
brew services list  # macOS
```

**Frontend won't start?**
```bash
# Check Node version
node --version  # Should be 18+

# Clear and reinstall
rm -rf node_modules package-lock.json
npm install
```

**Can't sync from Sheets?**
- Verify `credentials.json` exists in backend folder
- Check Sheet IDs in `.env` are correct
- Ensure service account has access to sheets

**Emails not sending?**
- Use Gmail App Password (not regular password)
- Enable 2FA first, then create app password
- Check SMTP settings in `.env`

## What Gets Built

✅ FastAPI backend with REST API  
✅ React frontend with Material-UI  
✅ MongoDB database with 3 collections  
✅ AI-powered matching engine  
✅ Google Sheets integration  
✅ Email notification system  
✅ Privacy filtering for sensitive data  
✅ Beautiful dashboard with charts  

## Next Steps

1. **Add More Data**: Update Google Sheets and re-sync
2. **Customize Matching**: Adjust threshold in Matches page
3. **Review Results**: Check Dashboard for statistics
4. **Send Notifications**: Enable in Run Matching dialog

## Docker Alternative (Even Faster!)

If you have Docker installed:

```bash
# Start everything with one command
docker-compose up -d

# View logs
docker-compose logs -f

# Stop everything
docker-compose down
```

Access:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Important URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **MongoDB**: mongodb://localhost:27017

## Common Commands

```bash
# Backend
cd backend
source venv/bin/activate
python run.py

# Frontend
cd frontend
npm run dev

# MongoDB (macOS)
brew services start mongodb-community
brew services stop mongodb-community

# Docker
docker-compose up -d      # Start all services
docker-compose down       # Stop all services
docker-compose logs -f    # View logs
```

## Support

- Check `README.md` for detailed documentation
- See `SETUP_GUIDE.md` for comprehensive setup instructions
- Review `ARCHITECTURE.md` for system design
- Read `PRIVACY_POLICY.md` for privacy details

---

**Time to working app**: ~5 minutes  
**Questions?** Check the API docs at http://localhost:8000/docs

