"""
Google Sheets Integration Service
Reads from Bench and Demand tabs, writes to Output tab
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from typing import List, Dict, Any
from app.config import get_settings
from app.services.cv_analyzer import CVAnalyzer
from app.database import get_database

settings = get_settings()


class GoogleSheetsService:
    """Service to interact with Google Sheets API"""
    
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']  # Read AND write
    
    def __init__(self):
        self.cv_analyzer = CVAnalyzer()
        self.service = None
        
    def authenticate(self):
        """Authenticate with Google Sheets API"""
        try:
            creds = service_account.Credentials.from_service_account_file(
                settings.google_sheets_credentials_path,
                scopes=self.SCOPES
            )
            self.service = build('sheets', 'v4', credentials=creds)
            return True
        except Exception as e:
            print(f"Authentication error: {e}")
            return False
    
    def read_sheet(self, spreadsheet_id: str, range_name: str) -> List[List[Any]]:
        """Read data from a Google Sheet"""
        try:
            if not self.service:
                self.authenticate()
            
            result = self.service.spreadsheets().values().get(
                spreadsheetId=spreadsheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            return values
        except HttpError as error:
            print(f"An error occurred: {error}")
            return []
    
    def write_to_output(self, spreadsheet_id: str, matches: List[Dict[str, Any]]):
        """Write matches to Output tab"""
        try:
            if not self.service:
                self.authenticate()
            
            # Prepare data for Output sheet
            # Header: Demand ID | Candidate | Scoring Match | Candidate Summary to DM | Candidate Preparation Summary
            values = [
                ['Demand ID', 'Candidate', 'Scoring Match', 'Candidate Summary to DM', 'Candidate Preparation Summary']
            ]
            
            for match in matches:
                row = [
                    match.get('demand_id', ''),
                    match.get('candidate_name', ''),
                    str(match.get('match_score', 0)),
                    match.get('candidate_summary_to_dm', ''),
                    match.get('candidate_preparation_summary', '')
                ]
                values.append(row)
            
            # Clear existing data first
            clear_range = 'Output!A:E'
            self.service.spreadsheets().values().clear(
                spreadsheetId=spreadsheet_id,
                range=clear_range,
                body={}
            ).execute()
            
            # Write new data
            body = {'values': values}
            result = self.service.spreadsheets().values().update(
                spreadsheetId=spreadsheet_id,
                range='Output!A1',
                valueInputOption='RAW',
                body=body
            ).execute()
            
            print(f"✅ Written {len(values)-1} matches to Output sheet")
            return True
            
        except HttpError as error:
            print(f"Error writing to sheet: {error}")
            return False
    
    def parse_candidates_from_bench(self, sheet_id: str) -> List[Dict[str, Any]]:
        """
        Parse candidate data from Bench tab
        Columns: Name | Work_Profile | Specialization | Discipline | Grade | Location | CV Link
        """
        values = self.read_sheet(sheet_id, 'Bench!A:G')
        
        if not values or len(values) < 2:
            print("No data found in Bench tab")
            return []
        
        # First row is header
        headers = values[0]
        candidates = []
        
        print(f"📊 Processing {len(values)-1} candidates from Bench tab...")
        
        for idx, row in enumerate(values[1:], start=2):
            try:
                # Pad row if necessary
                while len(row) < 7:
                    row.append('')
                
                candidate_raw = dict(zip(headers, row))
                
                name = candidate_raw.get('Name', '').strip()
                if not name:
                    continue
                
                cv_link = candidate_raw.get('CV Link', '').strip()
                
                # Download and analyze CV
                print(f"  Processing candidate {idx-1}: {name}...")
                cv_text = None
                skills = []
                
                if cv_link:
                    print(f"    Downloading CV from: {cv_link}")
                    cv_text = self.cv_analyzer.download_cv_text(cv_link)
                    if cv_text:
                        print(f"    ✅ CV downloaded ({len(cv_text)} chars)")
                        skills = self.cv_analyzer.extract_skills_from_cv(cv_text)
                        print(f"    ✅ Extracted {len(skills)} skills")
                    else:
                        print(f"    ⚠️  Could not download CV")
                
                candidate = {
                    'name': name,
                    'work_profile': candidate_raw.get('Work_Profile', '').strip(),
                    'specialization': candidate_raw.get('Specialization', '').strip(),
                    'discipline': candidate_raw.get('Discipline', '').strip(),
                    'grade': candidate_raw.get('Grade', '').strip(),
                    'location': candidate_raw.get('Location', '').strip(),
                    'cv_link': cv_link,
                    'cv_text': cv_text,
                    'skills': skills
                }
                
                candidates.append(candidate)
                
            except Exception as e:
                print(f"Error processing candidate row {idx}: {e}")
                continue
        
        print(f"✅ Successfully processed {len(candidates)} candidates")
        return candidates
    
    def parse_demands_from_demand(self, sheet_id: str) -> List[Dict[str, Any]]:
        """
        Parse demand data from Demand tab
        Columns to read: Id | Confidence_level | Work_Profile | Specialization | Discipline | 
                        Grades | Risk_status | Location | Requirements | Comment | 
                        Technical_skills | Non_technical_skills | English_Level | Practice
        """
        # Read more columns to get all needed data
        values = self.read_sheet(sheet_id, 'Demand!A:Y')  # Read up to column Y to be safe
        
        if not values or len(values) < 2:
            print("No data found in Demand tab")
            return []
        
        # First row is header
        headers = [str(h).strip() for h in values[0]]
        demands = []
        
        print(f"📊 Processing {len(values)-1} demands from Demand tab...")
        print(f"Headers found: {headers}")
        
        for idx, row in enumerate(values[1:], start=2):
            try:
                # Pad row if necessary
                while len(row) < len(headers):
                    row.append('')
                
                demand_raw = dict(zip(headers, row))
                
                demand_id = demand_raw.get('Id', '').strip()
                if not demand_id:
                    continue
                
                demand = {
                    'demand_id': demand_id,
                    'confidence_level': demand_raw.get('Confidence_level', '').strip(),
                    'work_profile': demand_raw.get('Work_Profile', '').strip(),
                    'specialization': demand_raw.get('Specialization', '').strip(),
                    'discipline': demand_raw.get('Discipline', '').strip(),
                    'grades': demand_raw.get('Grades', '').strip(),
                    'risk_status': demand_raw.get('Risk_status', '').strip(),
                    'location': demand_raw.get('Location', '').strip(),
                    'requirements': demand_raw.get('Requirements', '').strip(),
                    'comment': demand_raw.get('Comment', '').strip(),
                    'technical_skills': demand_raw.get('Technical_skills', '').strip(),
                    'non_technical_skills': demand_raw.get('Non_technical_skills', '').strip(),
                    'english_level': demand_raw.get('English_Level', '').strip(),
                    'practice': demand_raw.get('Practice', '').strip()
                }
                
                demands.append(demand)
                print(f"  ✅ Processed demand: {demand_id}")
                
            except Exception as e:
                print(f"Error processing demand row {idx}: {e}")
                continue
        
        print(f"✅ Successfully processed {len(demands)} demands")
        return demands
