# Google Sheets API Credentials Setup Guide

## Overview

To sync data from Google Sheets, you need to create a **Service Account** in Google Cloud Platform and download credentials.

---

## Step-by-Step Setup

### Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **"Select a project"** → **"New Project"**
3. Name it: `Project Assigner`
4. Click **"Create"**
5. Wait for the project to be created (~30 seconds)

### Step 2: Enable Google Sheets API

1. Make sure your new project is selected (top left dropdown)
2. Go to **"APIs & Services"** → **"Library"**
   - Or direct link: https://console.cloud.google.com/apis/library
3. Search for: `Google Sheets API`
4. Click on **"Google Sheets API"**
5. Click **"Enable"**

### Step 3: Create Service Account

1. Go to **"APIs & Services"** → **"Credentials"**
   - Or direct link: https://console.cloud.google.com/apis/credentials
2. Click **"Create Credentials"** → **"Service Account"**
3. Fill in details:
   - **Service account name**: `project-assigner-service`
   - **Service account ID**: (auto-generated)
   - **Description**: `Service account for Project Assigner to read Google Sheets`
4. Click **"Create and Continue"**
5. Skip the optional steps:
   - **Grant this service account access to project**: Click "Continue"
   - **Grant users access to this service account**: Click "Done"

### Step 4: Download Credentials JSON

1. In the **"Credentials"** page, find your service account in the list
2. Click on the service account email (looks like: `project-assigner-service@...`)
3. Go to **"Keys"** tab
4. Click **"Add Key"** → **"Create new key"**
5. Choose **"JSON"** format
6. Click **"Create"**
7. A JSON file will be downloaded automatically (e.g., `project-assigner-abc123.json`)

### Step 5: Save Credentials File

1. **Rename** the downloaded file to `credentials.json`
2. **Move** it to your backend directory:
   ```bash
   mv ~/Downloads/project-assigner-abc123.json /Users/mmohanraaji/Documents/E/project_assigner/Project_Assigner_2/backend/credentials.json
   ```

### Step 6: Share Google Sheets with Service Account

This is **CRITICAL** - your service account needs permission to read your sheets!

1. Open the downloaded `credentials.json` file
2. Find the `client_email` field (looks like: `project-assigner-service@xyz.iam.gserviceaccount.com`)
3. **Copy that email address**
4. Open your **Candidate Google Sheet**
5. Click **"Share"** button (top right)
6. Paste the service account email
7. Set permission to **"Viewer"**
8. Uncheck **"Notify people"**
9. Click **"Share"**
10. **Repeat** for your **Demand Google Sheet**

---

## File Structure

Your `credentials.json` should look like this:

```json
{
  "type": "service_account",
  "project_id": "project-assigner-123456",
  "private_key_id": "abc123...",
  "private_key": "-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----\n",
  "client_email": "project-assigner-service@project-assigner-123456.iam.gserviceaccount.com",
  "client_id": "123456789...",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/..."
}
```

**Important fields:**
- `client_email` - This is what you share your sheets with
- `private_key` - Used to authenticate API calls
- Never commit this file to git!

---

## Verify Setup

### Test 1: Check File Exists

```bash
ls -la backend/credentials.json
```

Should show the file with proper permissions.

### Test 2: Check Service Account Email

```bash
cat backend/credentials.json | grep client_email
```

Copy this email and verify it's shared on your Google Sheets.

### Test 3: Try Syncing

1. Start your backend
2. Go to Settings page
3. Paste your Google Sheets URLs
4. Click "Save Settings"
5. Go to Sync Data page
6. Click "Sync All Data"

If successful, you'll see: `Successfully synced X candidates and Y demands!`

---

## Common Issues

### Error: "Failed to authenticate with Google Sheets"

**Solution:**
- Check `credentials.json` exists in `backend/` directory
- Verify JSON is valid (no syntax errors)
- Check `GOOGLE_SHEETS_CREDENTIALS_PATH` in `.env` is set to `credentials.json`

### Error: "The caller does not have permission"

**Solution:**
- Your service account email is NOT shared with the Google Sheet
- Open your sheet → Click Share → Add the service account email
- Give "Viewer" permission

### Error: "Unable to parse range"

**Solution:**
- Your sheet must be named "Sheet1" (default name)
- Or modify the code to use your sheet name
- Check that your sheet has the correct columns in the header row

### Error: "Failed to read from Google Sheets"

**Solution:**
- Sheet ID in settings is incorrect
- Sheet is not shared with service account
- Sheet has been deleted or moved

---

## Google Sheets Format Requirements

### Candidates Sheet (Sheet1)

**Required Columns (in order):**
1. Name
2. Email
3. CV
4. Discipline
5. Grade
6. Location
7. Skills (comma-separated)
8. Experience (number)

**Example:**
| Name | Email | CV | Discipline | Grade | Location | Skills | Experience |
|------|-------|-----|-----------|-------|----------|--------|------------|
| John Doe | john@email.com | Experienced Python developer... | Engineering | Senior | New York | Python, React, AWS | 5 |

### Demands Sheet (Sheet1)

**Required Columns (in order):**
1. Account (will be filtered out)
2. Delivery Manager (will be filtered out)
3. Project
4. JD (Job Description)
5. Location
6. Required Skills (comma-separated)
7. Discipline
8. Grade
9. Positions (number)

**Example:**
| Account | Delivery Manager | Project | JD | Location | Required Skills | Discipline | Grade | Positions |
|---------|------------------|---------|-----|----------|----------------|------------|-------|-----------|
| Acme Corp | Jane Smith | E-commerce | Need Python dev... | New York | Python, FastAPI | Engineering | Senior | 2 |

**Note:** Account and Delivery Manager columns are automatically filtered out before AI processing for privacy!

---

## Security Best Practices

1. **Never share credentials.json publicly**
   - It's in `.gitignore` by default
   - Contains private keys

2. **Use least privilege**
   - Service account only needs "Viewer" permission
   - Never give "Editor" permission

3. **Rotate keys periodically**
   - Delete old keys after creating new ones
   - Update credentials.json

4. **Monitor usage**
   - Check Google Cloud Console for API usage
   - Set up alerts for unusual activity

---

## API Quotas

**Free Tier Limits:**
- 60 read requests per minute per user
- 500 read requests per 100 seconds per user

Your application should stay well within these limits. If you sync frequently, consider:
- Implementing caching
- Rate limiting sync operations
- Using batch operations

---

## Troubleshooting Commands

```bash
# Check if credentials file exists
cat backend/credentials.json | grep client_email

# Test Google Sheets API access (requires Python)
cd backend
source venv/bin/activate
python -c "
from google.oauth2 import service_account
credentials = service_account.Credentials.from_service_account_file('credentials.json')
print('✅ Credentials loaded successfully!')
print('Service Account Email:', credentials.service_account_email)
"
```

---

## Alternative: OAuth2 (Not Recommended for This Use Case)

Service Accounts are recommended for server-to-server communication. If you need user-specific access, you could use OAuth2, but it requires:
- User login flow
- Token refresh logic
- More complex setup

For automated syncing, **Service Accounts are the best choice**.

---

**Once setup is complete, you can sync data with just one click in the UI!** 🚀

