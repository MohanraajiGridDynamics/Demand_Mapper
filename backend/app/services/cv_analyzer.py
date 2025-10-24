"""
CV Analyzer Service
Downloads and extracts text from CV links
"""

import re
import requests
from typing import Optional, List
from io import BytesIO
import PyPDF2


class CVAnalyzer:
    """Service to download and analyze CVs"""
    
    @staticmethod
    def download_cv_text(cv_link: str) -> Optional[str]:
        """Download and extract text from CV link"""
        if not cv_link:
            return None
        
        try:
            # Handle Google Drive links
            if 'drive.google.com' in cv_link:
                return CVAnalyzer._download_google_drive_cv(cv_link)
            
            # Handle direct PDF links
            elif cv_link.lower().endswith('.pdf'):
                return CVAnalyzer._download_pdf_cv(cv_link)
            
            # Handle Google Docs
            elif 'docs.google.com' in cv_link:
                return CVAnalyzer._download_google_doc_cv(cv_link)
            
            # Try as generic text/PDF
            else:
                return CVAnalyzer._download_generic_cv(cv_link)
                
        except Exception as e:
            print(f"Error downloading CV from {cv_link}: {e}")
            return None
    
    @staticmethod
    def _download_google_drive_cv(url: str) -> Optional[str]:
        """Download CV from Google Drive"""
        try:
            # Extract file ID from URL
            file_id = None
            if '/file/d/' in url:
                file_id = url.split('/file/d/')[1].split('/')[0]
            elif 'id=' in url:
                file_id = url.split('id=')[1].split('&')[0]
            
            if not file_id:
                return None
            
            # Use Google Drive export link
            export_url = f'https://drive.google.com/uc?export=download&id={file_id}'
            
            response = requests.get(export_url, timeout=30)
            if response.status_code == 200:
                # Try to extract PDF text
                try:
                    pdf_file = BytesIO(response.content)
                    pdf_reader = PyPDF2.PdfReader(pdf_file)
                    text = ''
                    for page in pdf_reader.pages:
                        text += page.extract_text() + '\n'
                    return text.strip() if text.strip() else None
                except:
                    # If not PDF, try as text
                    return response.text[:10000]  # Limit to 10k chars
            
            return None
        except Exception as e:
            print(f"Error with Google Drive CV: {e}")
            return None
    
    @staticmethod
    def _download_pdf_cv(url: str) -> Optional[str]:
        """Download and extract text from PDF"""
        try:
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                pdf_file = BytesIO(response.content)
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                text = ''
                for page in pdf_reader.pages:
                    text += page.extract_text() + '\n'
                return text.strip() if text.strip() else None
            return None
        except Exception as e:
            print(f"Error with PDF CV: {e}")
            return None
    
    @staticmethod
    def _download_google_doc_cv(url: str) -> Optional[str]:
        """Download text from Google Doc"""
        try:
            # Convert to export URL
            doc_id = None
            if '/document/d/' in url:
                doc_id = url.split('/document/d/')[1].split('/')[0]
            
            if doc_id:
                export_url = f'https://docs.google.com/document/d/{doc_id}/export?format=txt'
                response = requests.get(export_url, timeout=30)
                if response.status_code == 200:
                    return response.text[:10000]  # Limit to 10k chars
            
            return None
        except Exception as e:
            print(f"Error with Google Doc CV: {e}")
            return None
    
    @staticmethod
    def _download_generic_cv(url: str) -> Optional[str]:
        """Try to download as generic file"""
        try:
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                # Try as PDF first
                try:
                    pdf_file = BytesIO(response.content)
                    pdf_reader = PyPDF2.PdfReader(pdf_file)
                    text = ''
                    for page in pdf_reader.pages:
                        text += page.extract_text() + '\n'
                    return text.strip() if text.strip() else None
                except:
                    # Try as text
                    return response.text[:10000]
            return None
        except Exception as e:
            print(f"Error with generic CV download: {e}")
            return None
    
    @staticmethod
    def extract_skills_from_cv(cv_text: str) -> List[str]:
        """Extract technical skills from CV text"""
        if not cv_text:
            return []
        
        # Common technical skills patterns
        skill_keywords = [
            # Programming Languages
            r'\bpython\b', r'\bjava\b', r'\bjavascript\b', r'\btypescript\b', 
            r'\bc\+\+\b', r'\bc#\b', r'\bruby\b', r'\bgo\b', r'\brust\b', 
            r'\bphp\b', r'\bswift\b', r'\bkotlin\b', r'\bscala\b',
            # Frameworks
            r'\breact\b', r'\bangular\b', r'\bvue\b', r'\bdjango\b', 
            r'\bflask\b', r'\bfastapi\b', r'\bspring\b', r'\bexpress\b', 
            r'\bnode\.js\b', r'\bnext\.js\b', r'\b\.net\b',
            # Databases
            r'\bmongodb\b', r'\bpostgresql\b', r'\bmysql\b', r'\redis\b', 
            r'\belasticsearch\b', r'\bdynamodb\b', r'\bcassandra\b', r'\bsql\b',
            # Cloud & DevOps
            r'\baws\b', r'\bazure\b', r'\bgcp\b', r'\bdocker\b', 
            r'\bkubernetes\b', r'\bterraform\b', r'\bjenkins\b', 
            r'\bgitlab\b', r'\bci/cd\b', r'\bansible\b',
            # Data & AI
            r'\bmachine learning\b', r'\bdeep learning\b', r'\bnlp\b', 
            r'\bcomputer vision\b', r'\btensorflow\b', r'\bpytorch\b', 
            r'\bscikit-learn\b', r'\bpandas\b', r'\bnumpy\b', 
            r'\bspark\b', r'\bhadoop\b', r'\bkafka\b',
            # Other
            r'\brest api\b', r'\bgraphql\b', r'\bmicroservices\b', 
            r'\bagile\b', r'\bscrum\b', r'\bgit\b', r'\blinux\b',
            r'\bapi\b', r'\bhtml\b', r'\bcss\b', r'\bsass\b'
        ]
        
        skills = set()
        cv_lower = cv_text.lower()
        
        for pattern in skill_keywords:
            matches = re.findall(pattern, cv_lower, re.IGNORECASE)
            for match in matches:
                # Clean up the match
                skill = match.replace('\\b', '').strip()
                if skill:
                    skills.add(skill)
        
        return list(skills)

