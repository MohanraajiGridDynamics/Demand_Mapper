# Privacy and Data Handling Policy

## Overview

The Project Assigner system is designed with privacy as a fundamental principle. This document outlines how sensitive information is protected throughout the matching process.

## Data Classification

### Sensitive Information (Never sent to AI)

The following data is **NEVER** exposed to AI models or external services:

#### Candidate Data
- Full name
- Email address
- Phone numbers
- Physical addresses
- Employee ID
- Social Security Numbers
- Any personally identifiable information (PII)

#### Demand/Project Data
- Account names
- Client names
- Company names
- Delivery manager names
- Manager contact information
- Project codes
- Billing rates
- Cost information
- Confidential business information

### Non-Sensitive Information (Used for AI Matching)

The following anonymized data is used for matching:

#### Candidate Profile
- Skills list (technical skills only)
- Discipline (e.g., Engineering, Design)
- Grade/Level (e.g., Junior, Senior)
- Location (city/region only)
- Years of experience
- Technical summary (sanitized)

#### Job Requirements
- Required skills
- Required discipline
- Required grade/level
- Location
- Technical requirements (sanitized)

## Privacy Protection Mechanisms

### 1. Privacy Filter Service

All data passes through a `PrivacyFilter` class before being processed:

```python
# Example of filtered candidate data
{
    'skills': ['Python', 'React', 'AWS'],
    'discipline': 'Software Engineering',
    'grade': 'Senior',
    'location': 'New York',
    'experience_years': 5
}
```

Personal information is completely removed from this filtered view.

### 2. Data Sanitization

#### CV Sanitization
- Email addresses → Replaced with `[EMAIL]`
- Phone numbers → Replaced with `[PHONE]`
- Addresses → Replaced with `[ADDRESS]`
- Only technical content is retained

#### Job Description Sanitization
- Company names → Replaced with `[COMPANY]`
- Client names → Replaced with `[CLIENT]`
- Contact information → Removed
- Only requirements and technical details retained

### 3. Database Storage

**What is stored:**
- Candidate profiles (with contact info for notifications)
- Demand details (with project info for reference)
- Match results and scores
- Email notification status

**Security measures:**
- MongoDB connection with authentication
- Secure environment variables
- No sensitive data in logs
- Regular backups with encryption

### 4. AI Processing

**AI receives:**
- Only filtered, anonymized technical data
- No names, emails, or personal identifiers
- No account or client information
- No confidential business data

**AI returns:**
- Match scores (0-10)
- Component scores (skills, location, grade, discipline)
- Technical reasoning (no personal details)

## Data Flow

```
Google Sheets → Privacy Filter → Database → Privacy Filter → AI → Match Scores → Database
                    ↓                                                                ↓
            (Strip sensitive info)                                    (Store with references)
```

## Email Notifications

When sending notifications to candidates:
- **Sent:** Candidate's own contact information
- **Sent:** General match scores
- **Sent:** Generic project opportunity details
- **NOT Sent:** Account names, client details, manager names
- **NOT Sent:** Other candidates' information
- **NOT Sent:** Confidential project details

Example notification content:
```
"You have been matched to a project opportunity with a score of 8.5/10.
Skills match: Python, React, AWS
Location: New York
Be prepared for a potential interview next week."
```

## Compliance

### Data Protection
- **Principle of Data Minimization**: Only collect and process necessary data
- **Purpose Limitation**: Data used only for matching purposes
- **Storage Limitation**: Data retained only as long as necessary
- **Accuracy**: Regular syncs ensure data is current

### Access Control
- Service accounts with minimal required permissions
- Read-only access to Google Sheets
- Secure credentials storage
- Environment variable protection

### Audit Trail
- All matches are logged with timestamps
- Notification status tracked
- No sensitive data in application logs

## User Rights

### For Candidates
- Right to access their data
- Right to update information via Google Sheets
- Right to request data deletion
- Notification of matching opportunities

### For Administrators
- View match results and scores
- Sync data from authorized sources
- Run matching algorithms
- Send notifications to matched candidates

## Third-Party Services

### Google Sheets API
- **Purpose**: Data import only
- **Access**: Read-only via service account
- **Data**: Full candidate and demand data (but filtered before AI processing)
- **Retention**: No data stored by Google beyond sheet contents

### OpenAI / Anthropic
- **Purpose**: AI matching and scoring
- **Access**: Filtered, anonymized data only
- **Data**: Technical skills, requirements, and anonymous attributes
- **Retention**: Per provider's API usage policy (transient)

### Email Service (SMTP)
- **Purpose**: Send notifications to matched candidates
- **Access**: Candidate email and match summary only
- **Data**: No sensitive account or business information
- **Retention**: Per SMTP provider's policy

## Security Measures

1. **Environment Variables**: All credentials stored securely in `.env` files
2. **Service Accounts**: Minimal permission Google Cloud service accounts
3. **API Keys**: Encrypted storage of AI provider API keys
4. **Database**: MongoDB with authentication enabled
5. **HTTPS**: All production deployments use HTTPS
6. **Input Validation**: All user inputs sanitized and validated

## Incident Response

In case of a data breach or security incident:
1. Immediately disable affected services
2. Assess scope of breach
3. Notify affected parties if personal data compromised
4. Review and strengthen security measures
5. Document incident and response

## Updates to This Policy

This privacy policy may be updated as the system evolves. All updates will be documented with dates and version numbers.

**Last Updated**: October 23, 2025
**Version**: 1.0

## Contact

For questions about privacy and data handling:
- Review system documentation
- Check source code in `backend/app/services/privacy_filter.py`
- Contact system administrator

---

**Remember**: Privacy is not a feature, it's a fundamental right. This system is designed to respect that right at every level.

