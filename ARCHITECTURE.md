# System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                          Frontend (React)                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐   │
│  │Dashboard │  │Candidates│  │ Demands  │  │   Matches    │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────────┘   │
│                           ↓                                      │
│                    Material-UI + Recharts                        │
└───────────────────────────┬─────────────────────────────────────┘
                            │ HTTP/REST API
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│                     Backend (FastAPI)                            │
│                                                                   │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                    API Layer                                │ │
│  │  • /candidates  • /demands  • /matching  • /sync           │ │
│  └──────────────┬──────────────────────────────────────────────┘ │
│                 │                                                 │
│  ┌──────────────┴──────────────────────────────────────────────┐ │
│  │                  Business Logic Layer                        │ │
│  │  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐      │ │
│  │  │  Privacy    │  │ AI Matcher   │  │   Email      │      │ │
│  │  │  Filter     │  │   Service    │  │   Service    │      │ │
│  │  └─────────────┘  └──────────────┘  └──────────────┘      │ │
│  │  ┌─────────────────────────────────────────────────────┐  │ │
│  │  │         Google Sheets Service                       │  │ │
│  │  └─────────────────────────────────────────────────────┘  │ │
│  └────────────────────────────────────────────────────────────┘ │
│                 │                                                 │
│  ┌──────────────┴──────────────────────────────────────────────┐ │
│  │                    Data Layer                                │ │
│  │           MongoDB Models & Database Connection              │ │
│  └──────────────────────────────────────────────────────────────┘ │
└───────────────────┬─────────────────────┬───────────────────────┘
                    │                     │
         ┌──────────┴──────────┐  ┌──────┴─────────┐
         │   MongoDB Database  │  │  External APIs  │
         │  • candidates       │  │  • OpenAI/Claude│
         │  • demands          │  │  • Google Sheets│
         │  • matches          │  │  • SMTP Server  │
         └─────────────────────┘  └────────────────┘
```

## Component Details

### Frontend Layer

#### Technology Stack
- **React 18**: Modern React with hooks
- **Material-UI (MUI)**: Component library for consistent UI
- **React Router v6**: Client-side routing
- **Axios**: HTTP client for API calls
- **Recharts**: Data visualization
- **React Toastify**: Toast notifications
- **Vite**: Build tool and dev server

#### Key Components

1. **Layout Component**
   - Responsive sidebar navigation
   - Top app bar
   - Mobile-friendly drawer

2. **Dashboard**
   - Statistics cards
   - Data visualizations
   - Quick actions

3. **Candidates Page**
   - Table view of all candidates
   - Filtering and search
   - Status indicators

4. **Demands Page**
   - Project demands listing
   - Required skills display
   - Status management

5. **Matches Page**
   - Match results table
   - Score visualizations
   - Run matching interface

6. **Sync Data Page**
   - Google Sheets sync controls
   - Status indicators
   - Configuration help

### Backend Layer

#### Technology Stack
- **FastAPI**: Modern Python web framework
- **Pydantic**: Data validation and serialization
- **Motor**: Async MongoDB driver
- **OpenAI/Anthropic**: AI matching
- **Google API Client**: Sheets integration
- **aiosmtplib**: Async email sending

#### API Endpoints

```
/api
├── /candidates
│   ├── GET    /              # List all candidates
│   ├── GET    /bench         # List bench candidates
│   ├── GET    /{id}          # Get candidate by ID
│   ├── POST   /              # Create candidate
│   ├── PUT    /{id}          # Update candidate
│   └── DELETE /{id}          # Delete candidate
│
├── /demands
│   ├── GET    /              # List all demands
│   ├── GET    /open          # List open demands
│   ├── GET    /{id}          # Get demand by ID
│   ├── POST   /              # Create demand
│   ├── PUT    /{id}          # Update demand
│   └── DELETE /{id}          # Delete demand
│
├── /matching
│   ├── POST   /run           # Run matching algorithm
│   ├── GET    /              # List all matches
│   ├── GET    /candidate/{id}# Get candidate matches
│   └── GET    /demand/{id}   # Get demand matches
│
└── /sync
    ├── POST   /candidates    # Sync from Sheets
    ├── POST   /demands       # Sync from Sheets
    └── POST   /all           # Sync all data
```

#### Services

##### 1. Privacy Filter Service
```python
class PrivacyFilter:
    - filter_candidate_for_ai()
    - filter_demand_for_ai()
    - extract_skills_from_text()
    - sanitize_cv_for_ai()
    - sanitize_jd_for_ai()
```

Purpose: Remove all sensitive information before AI processing

##### 2. AI Matcher Service
```python
class AIMatcherService:
    - calculate_match_score()
    - find_matches_for_candidate()
    - _openai_match()
    - _anthropic_match()
    - _rule_based_match()  # Fallback
```

Purpose: Score and match candidates to demands using AI

##### 3. Email Service
```python
class EmailService:
    - send_match_notification()
    - _create_match_email_html()
    - _create_match_email_text()
```

Purpose: Send professional email notifications

##### 4. Google Sheets Service
```python
class GoogleSheetsService:
    - authenticate()
    - read_sheet()
    - parse_candidates_from_sheet()
    - parse_demands_from_sheet()
```

Purpose: Import data from Google Sheets with privacy filtering

### Database Layer

#### MongoDB Collections

##### 1. Candidates Collection
```javascript
{
  _id: ObjectId,
  name: String,
  email: String,
  discipline: String,
  grade: String,
  location: String,
  skills: [String],
  experience_years: Number,
  availability_status: String,  // "bench" | "assigned"
  cv_summary: String,  // Sanitized
  created_at: DateTime,
  updated_at: DateTime
}
```

##### 2. Demands Collection
```javascript
{
  _id: ObjectId,
  project_name: String,
  required_skills: [String],
  required_discipline: String,
  required_grade: String,
  location: String,
  positions_count: Number,
  job_description_summary: String,  // Sanitized
  status: String,  // "open" | "closed" | "filled"
  created_at: DateTime,
  updated_at: DateTime
}
```

##### 3. Matches Collection
```javascript
{
  _id: ObjectId,
  candidate_id: String,
  demand_id: String,
  match_score: Number,  // 0-10
  skills_match_score: Number,
  location_match_score: Number,
  grade_match_score: Number,
  discipline_match_score: Number,
  reasoning: String,
  notification_sent: Boolean,
  created_at: DateTime
}
```

#### Indexing Strategy

```javascript
// Candidates
db.candidates.createIndex({ email: 1 }, { unique: true })
db.candidates.createIndex({ availability_status: 1 })

// Demands
db.demands.createIndex({ project_name: 1 })
db.demands.createIndex({ status: 1 })

// Matches
db.matches.createIndex({ candidate_id: 1, demand_id: 1 }, { unique: true })
db.matches.createIndex({ match_score: -1 })
db.matches.createIndex({ candidate_id: 1 })
db.matches.createIndex({ demand_id: 1 })
```

## Data Flow Diagrams

### 1. Sync Flow

```
Google Sheets
     ↓
[Read via API]
     ↓
Privacy Filter
     ↓
Sanitize & Extract Skills
     ↓
Store in MongoDB
```

### 2. Matching Flow

```
Trigger Match
     ↓
Get Bench Candidates
     ↓
Get Open Demands
     ↓
For each candidate:
  ↓
  Privacy Filter
  ↓
  AI Analysis → Score
  ↓
  Store Match if > threshold
  ↓
  Queue Email Notification
     ↓
Send Emails (Background)
```

### 3. AI Matching Process

```
Candidate (Filtered) + Demand (Filtered)
     ↓
Create AI Prompt (anonymized)
     ↓
Send to OpenAI/Claude
     ↓
Receive Scores:
  • Skills: 0-10
  • Location: 0-10
  • Grade: 0-10
  • Discipline: 0-10
     ↓
Calculate Overall Score (weighted)
     ↓
Generate Reasoning
     ↓
Return (Score, Components, Reasoning)
```

## Security Architecture

### Authentication & Authorization
- **Current**: Open API (development)
- **Future**: JWT-based authentication
- **Roles**: Admin, Viewer, Candidate

### Data Protection Layers

1. **Input Layer**: Validation and sanitization
2. **Processing Layer**: Privacy filter
3. **Storage Layer**: Encrypted credentials
4. **Transport Layer**: HTTPS in production
5. **Output Layer**: Filtered responses

### Environment Configuration

```
.env (Never committed)
├── Database credentials
├── API keys (encrypted)
├── SMTP credentials
├── Google Sheets credentials
└── Secret keys
```

## Scalability Considerations

### Current Architecture
- Single server deployment
- MongoDB on same or separate instance
- Synchronous processing with async I/O

### Future Enhancements

1. **Horizontal Scaling**
   - Load balancer
   - Multiple API servers
   - Shared database

2. **Caching Layer**
   - Redis for match results
   - Cache candidate/demand data
   - Session management

3. **Message Queue**
   - RabbitMQ/Celery for background jobs
   - Async matching processing
   - Email queue management

4. **Microservices**
   - Separate matching service
   - Separate notification service
   - API gateway

## Performance Optimization

### Current Optimizations
- Async database operations
- Background email sending
- Indexed database queries
- Pagination for large datasets

### Monitoring Points
- API response times
- Database query performance
- AI API latency
- Email delivery rate

## Deployment Architecture

### Development
```
localhost:3000 → Frontend (Vite dev server)
localhost:8000 → Backend (Uvicorn)
localhost:27017 → MongoDB
```

### Production (Recommended)
```
[Load Balancer]
     ↓
[Nginx] → Frontend (Static files)
     ↓
[Gunicorn/Uvicorn] → Backend (Multiple workers)
     ↓
[MongoDB Replica Set]
```

## Technology Choices Rationale

| Technology | Reason |
|------------|--------|
| FastAPI | Modern, fast, async support, auto-documentation |
| React | Component-based, large ecosystem, maintainable |
| MongoDB | Flexible schema, good for evolving data models |
| Material-UI | Professional look, accessibility, consistency |
| OpenAI/Claude | State-of-art AI for matching quality |
| Google Sheets | Easy data management for non-technical users |

---

**Version**: 1.0  
**Last Updated**: October 23, 2025

