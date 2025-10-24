# MongoDB Setup Guide

## Using MongoDB Atlas (Cloud)

Since you have a MongoDB Cloud cluster, here's how to connect it:

### Step 1: Get Your Connection String

1. Go to [MongoDB Atlas](https://cloud.mongodb.com/)
2. Log in to your account
3. Click on your cluster's **"Connect"** button
4. Choose **"Connect your application"**
5. Copy the connection string, it looks like:
   ```
   mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```

### Step 2: Update Your `.env` File

```bash
nano backend/.env
```

Replace the MongoDB URL:
```env
# Change this:
MONGODB_URL=mongodb://localhost:27017

# To your Atlas connection string:
MONGODB_URL=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
```

**Important**: Replace `username` and `password` with your actual credentials!

### Step 3: Restart Backend

Press Ctrl+C to stop the backend, then:
```bash
python run.py
```

You should see: `Connected to MongoDB`

---

## How to View MongoDB Data

### Option 1: MongoDB Atlas Web Interface (Recommended)

1. Go to [MongoDB Atlas](https://cloud.mongodb.com/)
2. Click on your cluster
3. Click **"Browse Collections"**
4. You'll see your database: `project_assigner`
5. View collections:
   - `candidates` - All candidate data
   - `demands` - All project demands
   - `matches` - AI-generated matches
   - `settings` - Google Sheets configuration

### Option 2: MongoDB Compass (Desktop App)

1. Download [MongoDB Compass](https://www.mongodb.com/try/download/compass)
2. Install and open it
3. Paste your connection string
4. Click "Connect"
5. Navigate through databases and collections visually

### Option 3: Command Line (mongosh)

```bash
# Install MongoDB Shell
brew install mongosh

# Connect to your cluster
mongosh "mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/"

# Use your database
use project_assigner

# View collections
show collections

# View candidates
db.candidates.find().pretty()

# View demands
db.demands.find().pretty()

# View matches
db.matches.find().pretty()

# View settings
db.settings.find().pretty()

# Count documents
db.candidates.countDocuments()
```

---

## Database Structure

### Collections Created:

1. **candidates**
   ```javascript
   {
     _id: ObjectId,
     name: "John Doe",
     email: "john@example.com",
     discipline: "Engineering",
     grade: "Senior",
     location: "New York",
     skills: ["Python", "React", "AWS"],
     experience_years: 5,
     availability_status: "bench",
     cv_summary: "sanitized CV text...",
     created_at: ISODate,
     updated_at: ISODate
   }
   ```

2. **demands**
   ```javascript
   {
     _id: ObjectId,
     project_name: "E-commerce Platform",
     required_skills: ["Python", "FastAPI", "Docker"],
     required_discipline: "Engineering",
     required_grade: "Senior",
     location: "New York",
     positions_count: 2,
     job_description_summary: "sanitized JD...",
     status: "open",
     created_at: ISODate,
     updated_at: ISODate
   }
   ```

3. **matches**
   ```javascript
   {
     _id: ObjectId,
     candidate_id: "string",
     demand_id: "string",
     match_score: 8.5,
     skills_match_score: 9.0,
     location_match_score: 10.0,
     grade_match_score: 10.0,
     discipline_match_score: 10.0,
     reasoning: "Skills match: 9/10...",
     notification_sent: true,
     created_at: ISODate
   }
   ```

4. **settings**
   ```javascript
   {
     _id: ObjectId,
     candidate_sheet_url: "https://docs.google.com/...",
     demand_sheet_url: "https://docs.google.com/...",
     candidate_sheet_id: "1abc123...",
     demand_sheet_id: "1def456...",
     email_notifications_enabled: true,
     match_threshold: 6.0,
     updated_at: ISODate
   }
   ```

---

## Useful MongoDB Queries

### Find all bench candidates
```javascript
db.candidates.find({ availability_status: "bench" })
```

### Find all high-scoring matches (score >= 8)
```javascript
db.matches.find({ match_score: { $gte: 8 } }).sort({ match_score: -1 })
```

### Find candidates with specific skills
```javascript
db.candidates.find({ skills: { $in: ["Python", "React"] } })
```

### Count matches per candidate
```javascript
db.matches.aggregate([
  { $group: { _id: "$candidate_id", count: { $sum: 1 } } }
])
```

### Find matches where notification wasn't sent
```javascript
db.matches.find({ notification_sent: false })
```

---

## Data Backup

### Export Data
```bash
# Export candidates
mongoexport --uri="your_connection_string" --db=project_assigner --collection=candidates --out=candidates_backup.json

# Export all collections
mongodump --uri="your_connection_string" --db=project_assigner --out=./backup
```

### Import Data
```bash
# Import candidates
mongoimport --uri="your_connection_string" --db=project_assigner --collection=candidates --file=candidates_backup.json

# Restore from dump
mongorestore --uri="your_connection_string" --db=project_assigner ./backup/project_assigner
```

---

## Troubleshooting

### Cannot connect to Atlas
- Check your IP is whitelisted in Atlas (Network Access)
- Verify username and password are correct
- Ensure connection string has correct format

### Database is empty
- Run "Sync Data" from the UI to import from Google Sheets
- Or manually create test data

### Slow queries
- MongoDB Atlas automatically indexes _id field
- For production, consider adding indexes:
  ```javascript
  db.candidates.createIndex({ email: 1 })
  db.candidates.createIndex({ availability_status: 1 })
  db.matches.createIndex({ match_score: -1 })
  ```

---

## Security Best Practices

1. **Never commit credentials**
   - `.env` is in `.gitignore`
   - Use environment variables in production

2. **Use read-only users for reporting**
   - Create separate user with read-only access

3. **Enable IP Whitelist**
   - In Atlas, whitelist only your IPs

4. **Regular backups**
   - Atlas provides automatic backups
   - Or use mongodump manually

---

**Your data is stored in MongoDB Atlas cloud and persists across restarts!**

