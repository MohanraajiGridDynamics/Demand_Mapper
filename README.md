# Project Assigner - AI-Powered Project Assignment System

An intelligent application that analyzes and matches bench candidates (employees not currently assigned to projects) with project demands based on their skillsets, experience, and requirements. The system uses AI to score matches and automatically sends notifications to suitable candidates.

## 🌟 Features

- **AI-Powered Matching**: Uses OpenAI GPT-4 or Anthropic Claude to intelligently match candidates to projects
- **Privacy-First Design**: Automatically filters sensitive information (account details, personal data) before AI processing
- **Google Sheets Integration**: Import candidate and demand data directly from Google Sheets
- **Automated Scoring**: Scores candidates out of 10 based on multiple factors (skills, location, grade, discipline)
- **Multi-Match Support**: Candidates can be matched to multiple demands
- **Email Notifications**: Automatically sends professional email notifications to matched candidates
- **Modern Dashboard**: Beautiful React-based UI with real-time data visualization
- **RESTful API**: FastAPI backend with comprehensive endpoints

## 🏗️ Architecture

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB
- **AI Integration**: OpenAI GPT-4 / Anthropic Claude
- **Email**: SMTP with async support
- **Google Sheets**: Google Sheets API v4

### Frontend
- **Framework**: React 18
- **UI Library**: Material-UI (MUI)
- **Charts**: Recharts
- **HTTP Client**: Axios
- **Routing**: React Router v6

## 📋 Prerequisites

- Python 3.9 - 3.13 (fully supported)
- Node.js 18+
- MongoDB (local or cloud)
- Google Cloud Project with Sheets API enabled
- OpenAI API key or Anthropic API key
- SMTP server credentials (e.g., Gmail)

## 🚀 Installation

### 1. Clone the Repository

```bash
cd /Users/mmohanraaji/Documents/E/project_assigner/Project_Assigner_2
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env with your configuration
nano .env
```

### 3. Google Sheets API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Sheets API
4. Create Service Account credentials
5. Download credentials as JSON
6. Save as `credentials.json` in the `backend` directory
7. Share your Google Sheets with the service account email

### 4. Configure Environment Variables

Edit `backend/.env`:

```env
# MongoDB
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=project_assigner

# Google Sheets
GOOGLE_SHEETS_CREDENTIALS_PATH=credentials.json
CANDIDATE_SHEET_ID=your_candidate_sheet_id_here
DEMAND_SHEET_ID=your_demand_sheet_id_here

# AI (choose one)
OPENAI_API_KEY=your_openai_api_key_here
# OR
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Email
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password_here
EMAIL_FROM=your_email@gmail.com

# Security
SECRET_KEY=generate_with_openssl_rand_hex_32
```

### 5. Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install
```

### 6. MongoDB Setup

Install and start MongoDB:

```bash
# macOS
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community

# Ubuntu
sudo apt-get install mongodb
sudo systemctl start mongodb

# Or use MongoDB Atlas (cloud)
```

## 🎯 Running the Application

### Start Backend

```bash
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: http://localhost:8000
API documentation: http://localhost:8000/docs

### Start Frontend

```bash
cd frontend
npm run dev
```

Frontend will be available at: http://localhost:3000

## 📊 Google Sheets Format

### Candidates Sheet (Sheet1)

| Name | Email | CV | Discipline | Grade | Location | Skills | Experience |
|------|-------|-------|------------|-------|----------|--------|------------|
| John Doe | john@example.com | [CV text] | Engineering | Senior | New York | Python, React, AWS | 5 |

### Demands Sheet (Sheet1)

| Account | Delivery Manager | Project | JD | Location | Required Skills | Discipline | Grade | Positions |
|---------|------------------|---------|-----|----------|----------------|------------|-------|-----------|
| [Private] | [Private] | Project X | [JD text] | New York | Python, Docker | Engineering | Senior | 2 |

**Note**: Account and Delivery Manager columns will be filtered out before AI processing to maintain privacy.

## 🔒 Privacy & Security

The system implements multiple layers of privacy protection:

1. **Privacy Filter Service**: Removes sensitive information before AI processing
   - Account names, delivery managers, personal identifiers
   - Email addresses and phone numbers in CVs
   - Company-specific information in job descriptions

2. **Data Sanitization**: Automatically sanitizes CVs and JDs
   - Removes personal contact information
   - Keeps only skills and technical requirements
   - Filters out confidential business data

3. **Filtered AI Prompts**: Only non-sensitive data is sent to AI models
   - Skills, discipline, grade, location
   - Technical requirements
   - Experience summaries (sanitized)

## 📖 Usage Guide

### 1. Sync Data from Google Sheets

1. Navigate to "Sync Data" page
2. Click "Sync All Data" to import both candidates and demands
3. Wait for confirmation message

### 2. Run Matching Algorithm

1. Go to "Matches" page
2. Click "Run Matching" button
3. Configure threshold (default: 6.0/10)
4. Choose whether to send email notifications
5. Click "Run Matching"

### 3. View Results

- **Dashboard**: Overview of system stats and visualizations
- **Candidates**: View all candidates and their status
- **Demands**: View all project demands
- **Matches**: Detailed match results with scores

### 4. Email Notifications

When matches are found with notification enabled, candidates receive:
- Professional email notification
- Match scores for each project
- Preparation reminder
- Top matching projects (up to 5)

## 🔧 API Endpoints

### Candidates
- `GET /api/candidates` - Get all candidates
- `GET /api/candidates/bench` - Get bench candidates
- `POST /api/candidates` - Create candidate
- `PUT /api/candidates/{id}` - Update candidate
- `DELETE /api/candidates/{id}` - Delete candidate

### Demands
- `GET /api/demands` - Get all demands
- `GET /api/demands/open` - Get open demands
- `POST /api/demands` - Create demand
- `PUT /api/demands/{id}` - Update demand
- `DELETE /api/demands/{id}` - Delete demand

### Matching
- `POST /api/matching/run` - Run matching algorithm
- `GET /api/matching` - Get all matches
- `GET /api/matching/candidate/{id}` - Get candidate matches
- `GET /api/matching/demand/{id}` - Get demand matches

### Sync
- `POST /api/sync/candidates` - Sync candidates from Sheets
- `POST /api/sync/demands` - Sync demands from Sheets
- `POST /api/sync/all` - Sync all data

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Dark/Light Theme**: Material-UI theming
- **Real-time Updates**: Toast notifications for all actions
- **Data Visualization**: Charts showing match distributions
- **Table Views**: Sortable, filterable data tables
- **Loading States**: Progress indicators for async operations

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📝 Matching Algorithm

The AI matching algorithm evaluates candidates across four dimensions:

1. **Skills Match (40% weight)**: Technical skills alignment
2. **Location Match (20% weight)**: Geographic compatibility
3. **Grade Match (20% weight)**: Seniority level match
4. **Discipline Match (20% weight)**: Domain expertise match

Each dimension is scored 0-10, and an overall weighted score is calculated. Matches above the threshold (default 6.0) are created and stored.

### Fallback Rule-Based Matching

If AI services are unavailable, the system falls back to a rule-based algorithm that provides reliable matching without external dependencies.

## 🔄 Workflow

1. **Data Import**: Sync candidates and demands from Google Sheets
2. **Privacy Filter**: Sensitive information is automatically removed
3. **AI Analysis**: AI analyzes filtered data and generates match scores
4. **Match Creation**: Matches above threshold are stored in database
5. **Notification**: Eligible candidates receive email notifications
6. **Review**: View and manage matches through dashboard

## 🛠️ Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running: `brew services list` or `sudo systemctl status mongodb`
- Check connection string in .env file

### Google Sheets Authentication Error
- Verify credentials.json is in backend directory
- Ensure Sheet IDs are correct in .env
- Check service account has access to sheets

### Email Sending Fails
- For Gmail, use App Password (not regular password)
- Enable 2FA and generate app-specific password
- Check SMTP settings in .env

### AI Matching Not Working
- Verify API key is valid and has credits
- Check network connectivity
- System will fall back to rule-based matching

## 🚀 Production Deployment

### Backend

```bash
# Use production WSGI server
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker

# Or use Docker
docker build -t project-assigner-backend .
docker run -p 8000:8000 project-assigner-backend
```

### Frontend

```bash
# Build for production
npm run build

# Serve with nginx or deploy to Vercel/Netlify
```

### Environment Considerations

- Use production MongoDB instance (MongoDB Atlas)
- Secure SECRET_KEY and API keys
- Enable HTTPS
- Configure CORS properly
- Set up monitoring and logging
- Regular backups of database

## 📄 License

This project is proprietary software. All rights reserved.

## 👥 Support

For issues or questions:
- Check API documentation at http://localhost:8000/docs
- Review system logs for error details
- Ensure all environment variables are properly configured

## 🎯 Future Enhancements

- Authentication and role-based access control
- Advanced filtering and search capabilities
- Interview scheduling integration
- Skills gap analysis
- Historical matching analytics
- Candidate profile management
- Multi-language support
- Mobile app

---

Built with ❤️ using FastAPI, React, and AI

