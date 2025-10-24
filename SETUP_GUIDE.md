# Quick Setup Guide

## Step 1: Install Prerequisites

### macOS
```bash
# Install Homebrew if not installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.9-3.13 (any version in this range works)
brew install python@3.9
# OR
brew install python@3.11
# OR use your existing Python 3.9-3.13

# Install Node.js 18+
brew install node

# Install MongoDB
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

### Ubuntu/Linux
```bash
# Update system
sudo apt update

# Install Python
sudo apt install python3.9 python3-pip python3-venv

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Install MongoDB
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
```

### Windows
1. Download and install Python 3.9+ from python.org
2. Download and install Node.js 18+ from nodejs.org
3. Download and install MongoDB Community from mongodb.com
4. Start MongoDB service from Services panel

## Step 2: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Step 3: Google Sheets API Setup

1. **Create Google Cloud Project**
   - Go to https://console.cloud.google.com/
   - Click "New Project"
   - Name it "Project Assigner"

2. **Enable Google Sheets API**
   - In the project dashboard, go to "APIs & Services" > "Library"
   - Search for "Google Sheets API"
   - Click and enable it

3. **Create Service Account**
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "Service Account"
   - Name it "project-assigner-service"
   - Click "Create and Continue"
   - Skip optional steps and click "Done"

4. **Download Credentials**
   - Click on the created service account
   - Go to "Keys" tab
   - Click "Add Key" > "Create New Key"
   - Choose "JSON" format
   - Save the downloaded file as `credentials.json` in the `backend` directory

5. **Prepare Google Sheets**
   - Create two Google Sheets (or use existing ones)
   - Open each sheet and copy the ID from the URL
     - URL format: `https://docs.google.com/spreadsheets/d/SHEET_ID_HERE/edit`
   - Share both sheets with the service account email (found in credentials.json)
     - Give "Viewer" permission

## Step 4: Get AI API Key

### Option A: OpenAI (Recommended)
1. Go to https://platform.openai.com/
2. Sign up or log in
3. Go to API Keys section
4. Click "Create new secret key"
5. Copy the key (starts with `sk-`)

### Option B: Anthropic Claude
1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Go to API Keys section
4. Create new key
5. Copy the key

## Step 5: Email Setup (Gmail)

1. **Enable 2-Factor Authentication**
   - Go to Google Account settings
   - Security > 2-Step Verification
   - Enable it

2. **Generate App Password**
   - Go to Security > 2-Step Verification
   - Scroll to "App passwords"
   - Select "Mail" and "Other (Custom name)"
   - Name it "Project Assigner"
   - Copy the 16-character password

## Step 6: Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env file
nano .env  # or use any text editor
```

Fill in these values:
```env
# MongoDB (leave as default if local)
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=project_assigner

# Google Sheets
GOOGLE_SHEETS_CREDENTIALS_PATH=credentials.json
CANDIDATE_SHEET_ID=paste_your_candidate_sheet_id_here
DEMAND_SHEET_ID=paste_your_demand_sheet_id_here

# AI - Paste ONE of these
OPENAI_API_KEY=sk-your_key_here
# OR
ANTHROPIC_API_KEY=your_key_here

# Email - Use Gmail app password
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_16_char_app_password
EMAIL_FROM=your_email@gmail.com

# Security - Generate with: openssl rand -hex 32
SECRET_KEY=paste_generated_secret_key_here
```

## Step 7: Frontend Setup

```bash
# Open new terminal
cd frontend

# Install dependencies
npm install
```

## Step 8: Prepare Google Sheets Data

### Candidates Sheet Format (Sheet1)
Create columns in this exact order:

| Name | Email | CV | Discipline | Grade | Location | Skills | Experience |
|------|-------|-----|-----------|-------|----------|--------|------------|
| John Smith | john@company.com | Experienced Python developer with 5 years in web development. Built scalable APIs using FastAPI and Django. | Software Engineering | Senior | New York | Python, FastAPI, Docker, AWS, React | 5 |
| Jane Doe | jane@company.com | Full-stack developer specializing in JavaScript frameworks. Expert in React and Node.js. | Software Engineering | Mid-Level | San Francisco | JavaScript, React, Node.js, MongoDB | 3 |

### Demands Sheet Format (Sheet1)
Create columns in this exact order:

| Account | Delivery Manager | Project | JD | Location | Required Skills | Discipline | Grade | Positions |
|---------|------------------|---------|-----|----------|----------------|------------|-------|-----------|
| Acme Corp | John Manager | E-commerce Platform | Need Python developer for building REST APIs and microservices. | New York | Python, FastAPI, Docker, PostgreSQL | Software Engineering | Senior | 2 |
| Tech Inc | Jane Manager | Mobile App Backend | Looking for Node.js developer to build scalable backend services. | San Francisco | Node.js, Express, MongoDB, AWS | Software Engineering | Mid-Level | 1 |

## Step 9: Start the Application

### Terminal 1 - Backend
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python -m uvicorn app.main:app --reload
```

Backend will start at: http://localhost:8000
Check API docs at: http://localhost:8000/docs

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

Frontend will start at: http://localhost:3000

## Step 10: Use the Application

1. **Open browser** to http://localhost:3000

2. **Sync Data**
   - Click "Sync Data" in sidebar
   - Click "Sync All Data"
   - Wait for success message
   - Verify data in "Candidates" and "Demands" pages

3. **Run Matching**
   - Click "Matches" in sidebar
   - Click "Run Matching" button
   - Set threshold (default 6.0 is good)
   - Enable email notifications if desired
   - Click "Run Matching"
   - Wait for completion

4. **View Results**
   - See matches in the table
   - Check Dashboard for statistics
   - Matched candidates will receive email notifications

## Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.9+

# Check if port 8000 is in use
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Frontend won't start
```bash
# Check Node version
node --version  # Should be 18+

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

### MongoDB connection error
```bash
# Check if MongoDB is running
brew services list  # macOS
sudo systemctl status mongod  # Linux
# Check Services panel on Windows

# Start MongoDB if not running
brew services start mongodb-community  # macOS
sudo systemctl start mongod  # Linux
```

### Google Sheets sync fails
- Verify credentials.json is in backend directory
- Check Sheet IDs in .env are correct
- Ensure service account email has access to sheets
- Make sure sheet names are "Sheet1"

### Email notifications not sending
- Use Gmail App Password, not regular password
- Enable 2-Factor Authentication first
- Check SMTP settings in .env
- Test with sendgrid or other SMTP services if Gmail doesn't work

## Next Steps

- Add more candidates and demands to Google Sheets
- Run matching regularly to find new matches
- Review match scores and reasoning
- Export results for further analysis
- Customize email templates in backend/app/services/email_service.py

## Support

If you encounter issues:
1. Check terminal output for error messages
2. Verify all environment variables in .env
3. Ensure MongoDB is running
4. Check API documentation at http://localhost:8000/docs
5. Review logs in terminal windows

Enjoy using Project Assigner! 🚀

