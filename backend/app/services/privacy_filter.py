"""
Privacy Filter Service
This service ensures that sensitive information is never exposed to AI models.
It extracts only skills, requirements, and technical information needed for matching.
"""

import re
from typing import Dict, List, Any


class PrivacyFilter:
    """Filter to remove sensitive information before sending to AI"""
    
    # Fields that should never be sent to AI
    SENSITIVE_FIELDS = {
        'name', 'email', 'phone', 'address', 'ssn', 'employee_id',
        'account', 'client', 'delivery_manager', 'manager_email',
        'salary', 'billing_rate', 'cost', 'project_code', 'account_name'
    }
    
    # Fields that can be sent to AI (non-sensitive)
    SAFE_FIELDS = {
        'skills', 'discipline', 'grade', 'location', 'experience_years',
        'required_skills', 'required_discipline', 'required_grade',
        'job_description_summary', 'cv_summary', 'positions_count'
    }
    
    @staticmethod
    def filter_candidate_for_ai(candidate: Dict[str, Any]) -> Dict[str, Any]:
        """Extract only non-sensitive information from candidate data"""
        filtered = {
            'skills': candidate.get('skills', []),
            'discipline': candidate.get('discipline', ''),
            'grade': candidate.get('grade', ''),
            'location': candidate.get('location', ''),
            'experience_years': candidate.get('experience_years', 0),
            'cv_summary': candidate.get('cv_summary', ''),
            'availability_status': candidate.get('availability_status', 'bench')
        }
        return filtered
    
    @staticmethod
    def filter_demand_for_ai(demand: Dict[str, Any]) -> Dict[str, Any]:
        """Extract only non-sensitive information from demand data"""
        filtered = {
            'required_skills': demand.get('required_skills', []),
            'required_discipline': demand.get('required_discipline', ''),
            'required_grade': demand.get('required_grade', ''),
            'location': demand.get('location', ''),
            'job_description_summary': demand.get('job_description_summary', ''),
            'positions_count': demand.get('positions_count', 1)
        }
        return filtered
    
    @staticmethod
    def extract_skills_from_text(text: str) -> List[str]:
        """Extract technical skills from text without exposing personal information"""
        if not text:
            return []
        
        # Common technical skills patterns
        skill_keywords = [
            # Programming Languages
            'python', 'java', 'javascript', 'typescript', 'c\\+\\+', 'c#', 'ruby', 'go', 'rust', 'php', 'swift', 'kotlin',
            # Frameworks
            'react', 'angular', 'vue', 'django', 'flask', 'fastapi', 'spring', 'express', 'node.js', 'next.js',
            # Databases
            'mongodb', 'postgresql', 'mysql', 'redis', 'elasticsearch', 'dynamodb', 'cassandra',
            # Cloud & DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins', 'gitlab', 'ci/cd',
            # Data & AI
            'machine learning', 'deep learning', 'nlp', 'computer vision', 'tensorflow', 'pytorch', 'scikit-learn',
            'data analysis', 'pandas', 'numpy', 'spark', 'hadoop',
            # Other
            'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'git', 'linux', 'sql'
        ]
        
        skills = []
        text_lower = text.lower()
        
        for skill in skill_keywords:
            if re.search(r'\b' + skill + r'\b', text_lower):
                skills.append(skill.replace('\\+\\+', '++').replace('\\', ''))
        
        return list(set(skills))
    
    @staticmethod
    def sanitize_cv_for_ai(cv_text: str) -> str:
        """Remove personal information from CV and keep only skills and experience"""
        if not cv_text:
            return ""
        
        # Remove email addresses
        cv_text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', cv_text)
        
        # Remove phone numbers
        cv_text = re.sub(r'\b\d{10,}\b', '[PHONE]', cv_text)
        cv_text = re.sub(r'\(\d{3}\)\s*\d{3}-\d{4}', '[PHONE]', cv_text)
        
        # Remove addresses (basic pattern)
        cv_text = re.sub(r'\d+\s+[\w\s]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd)', '[ADDRESS]', cv_text)
        
        return cv_text
    
    @staticmethod
    def sanitize_jd_for_ai(jd_text: str) -> str:
        """Remove company/client specific information from job description"""
        if not jd_text:
            return ""
        
        # Remove company names patterns (basic)
        jd_text = re.sub(r'(?:Company|Client|Account):\s*[\w\s&]+', '[COMPANY]', jd_text)
        
        # Remove email addresses
        jd_text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', jd_text)
        
        return jd_text

