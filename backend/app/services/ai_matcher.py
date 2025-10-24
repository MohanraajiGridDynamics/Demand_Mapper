"""
AI Matching Service
Comprehensive matching with weighted scoring and AI-generated summaries
"""

import json
from typing import Dict, List, Any, Tuple
from app.config import get_settings

settings = get_settings()

# Try to import AI libraries
try:
    from openai import AzureOpenAI, OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    AzureOpenAI = None
    OpenAI = None


class AIMatcherService:
    """AI-powered comprehensive matching service"""
    
    def __init__(self):
        self.openai_client = None
        self.ai_provider = self._initialize_ai()
    
    def _initialize_ai(self) -> str:
        """Initialize AI provider"""
        try:
            # Try Azure OpenAI first
            if (settings.azure_openai_api_key and 
                settings.azure_openai_endpoint and 
                settings.azure_openai_deployment_name and 
                OPENAI_AVAILABLE):
                self.openai_client = AzureOpenAI(
                    api_key=settings.azure_openai_api_key,
                    api_version=settings.azure_openai_api_version,
                    azure_endpoint=settings.azure_openai_endpoint
                )
                print(f"✅ Using Azure OpenAI with deployment: {settings.azure_openai_deployment_name}")
                return "azure_openai"
            # Try regular OpenAI
            elif settings.openai_api_key and OPENAI_AVAILABLE:
                self.openai_client = OpenAI(api_key=settings.openai_api_key)
                print("✅ Using OpenAI")
                return "openai"
            else:
                print("⚠️  No AI configured. Using rule-based matching.")
                return "rule_based"
        except Exception as e:
            print(f"⚠️  AI initialization failed: {e}. Using rule-based matching.")
            return "rule_based"
    
    def calculate_comprehensive_match(
        self,
        candidate: Dict[str, Any],
        demand: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Calculate comprehensive match between candidate and demand
        Returns full match details including summaries
        """
        
        if self.ai_provider in ["azure_openai", "openai"]:
            return self._ai_comprehensive_match(candidate, demand)
        else:
            return self._rule_based_comprehensive_match(candidate, demand)
    
    def _ai_comprehensive_match(
        self,
        candidate: Dict[str, Any],
        demand: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Use AI for comprehensive matching with summaries"""
        try:
            prompt = self._create_comprehensive_prompt(candidate, demand)
            
            # Determine model name
            if self.ai_provider == "azure_openai":
                model = settings.azure_openai_deployment_name
            else:
                model = "gpt-4"
            
            response = self.openai_client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert technical recruiter and staffing coordinator. Analyze candidates against job demands and provide detailed matching scores and professional summaries. Return ONLY valid JSON."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            
            # Structure the response
            match_result = {
                'demand_id': demand.get('demand_id'),
                'candidate_name': candidate.get('name'),
                'candidate_db_id': str(candidate.get('_id', candidate.get('id', ''))),
                'match_score': result.get('overall_score', 0),
                'work_profile_score': result.get('work_profile_score', 0),
                'specialization_score': result.get('specialization_score', 0),
                'discipline_score': result.get('discipline_score', 0),
                'grade_score': result.get('grade_score', 0),
                'location_score': result.get('location_score', 0),
                'technical_skills_score': result.get('technical_skills_score', 0),
                'non_technical_skills_score': result.get('non_technical_skills_score', 0),
                'candidate_summary_to_dm': result.get('candidate_summary_to_dm', ''),
                'candidate_preparation_summary': result.get('candidate_preparation_summary', ''),
                'synced_to_sheet': False
            }
            
            return match_result
            
        except Exception as e:
            print(f"AI matching error: {e}")
            return self._rule_based_comprehensive_match(candidate, demand)
    
    def _create_comprehensive_prompt(
        self,
        candidate: Dict[str, Any],
        demand: Dict[str, Any]
    ) -> str:
        """Create comprehensive prompt for AI matching"""
        
        # Extract candidate skills
        skills_text = ", ".join(candidate.get('skills', [])) if candidate.get('skills') else "Not specified"
        
        # Get CV excerpt
        cv_excerpt = ""
        if candidate.get('cv_text'):
            cv_excerpt = candidate['cv_text'][:2000]  # First 2000 chars
        
        return f"""Analyze this candidate-demand match and provide comprehensive scoring and summaries.

CANDIDATE PROFILE:
- Name: {candidate.get('name')}
- Work Profile: {candidate.get('work_profile')}
- Specialization: {candidate.get('specialization')}
- Discipline: {candidate.get('discipline')}
- Grade: {candidate.get('grade')}
- Location: {candidate.get('location')}
- Extracted Skills: {skills_text}
- CV Excerpt: {cv_excerpt}

JOB DEMAND (ID: {demand.get('demand_id')}):
- Work Profile: {demand.get('work_profile')}
- Specialization: {demand.get('specialization')}
- Discipline: {demand.get('discipline')}
- Grades Required: {demand.get('grades')}
- Location: {demand.get('location')}
- Requirements: {demand.get('requirements')}
- Technical Skills: {demand.get('technical_skills')}
- Non-technical Skills: {demand.get('non_technical_skills')}
- English Level: {demand.get('english_level')}
- Practice: {demand.get('practice')}
- Risk Status: {demand.get('risk_status')}
- Confidence Level: {demand.get('confidence_level')}
- Comments: {demand.get('comment')}

Provide your analysis in JSON format with these exact fields:
{{
  "overall_score": <0-10, weighted average>,
  "work_profile_score": <0-10>,
  "specialization_score": <0-10>,
  "discipline_score": <0-10>,
  "grade_score": <0-10>,
  "location_score": <0-10>,
  "technical_skills_score": <0-10>,
  "non_technical_skills_score": <0-10>,
  "candidate_summary_to_dm": "<Professional 2-3 sentence summary for Demand Manager explaining why this candidate is a good match, highlighting key strengths and relevant experience>",
  "candidate_preparation_summary": "<Practical 2-3 sentence guide for the candidate on what to prepare for the interview, which skills to review, and what to emphasize>"
}}

SCORING WEIGHTS:
- Technical Skills: 30%
- Work Profile: 20%
- Specialization: 15%
- Discipline: 10%
- Grade: 10%
- Location: 10%
- Non-technical Skills: 5%

Be thorough but concise in summaries. Focus on actionable insights."""
    
    def _rule_based_comprehensive_match(
        self,
        candidate: Dict[str, Any],
        demand: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Fallback rule-based matching with generated summaries"""
        
        scores = {}
        
        # Work Profile Match (20%)
        candidate_wp = candidate.get('work_profile', '').lower()
        demand_wp = demand.get('work_profile', '').lower()
        scores['work_profile_score'] = 10.0 if candidate_wp == demand_wp else 5.0 if candidate_wp in demand_wp or demand_wp in candidate_wp else 3.0
        
        # Specialization Match (15%)
        candidate_spec = candidate.get('specialization', '').lower()
        demand_spec = demand.get('specialization', '').lower()
        scores['specialization_score'] = 10.0 if candidate_spec == demand_spec else 6.0 if candidate_spec in demand_spec or demand_spec in candidate_spec else 3.0
        
        # Discipline Match (10%)
        candidate_disc = candidate.get('discipline', '').lower()
        demand_disc = demand.get('discipline', '').lower()
        scores['discipline_score'] = 10.0 if candidate_disc == demand_disc else 5.0
        
        # Grade Match (10%)
        candidate_grade = candidate.get('grade', '').lower()
        demand_grades = demand.get('grades', '').lower()
        scores['grade_score'] = 10.0 if candidate_grade in demand_grades else 6.0
        
        # Location Match (10%)
        candidate_loc = candidate.get('location', '').lower()
        demand_loc = demand.get('location', '').lower()
        scores['location_score'] = 10.0 if candidate_loc == demand_loc else 5.0
        
        # Technical Skills Match (30%)
        candidate_skills = set(s.lower() for s in candidate.get('skills', []))
        demand_skills_text = (demand.get('technical_skills', '') or '').lower()
        demand_skills = set(skill.strip() for skill in demand_skills_text.split(',') if skill.strip())
        
        if demand_skills and candidate_skills:
            skills_overlap = len(candidate_skills & demand_skills)
            scores['technical_skills_score'] = min(10, (skills_overlap / len(demand_skills)) * 10) if demand_skills else 5.0
        else:
            scores['technical_skills_score'] = 5.0
        
        # Non-technical Skills (5%)
        scores['non_technical_skills_score'] = 7.0  # Default reasonable score
        
        # Calculate overall weighted score
        overall_score = (
            scores['technical_skills_score'] * 0.30 +
            scores['work_profile_score'] * 0.20 +
            scores['specialization_score'] * 0.15 +
            scores['discipline_score'] * 0.10 +
            scores['grade_score'] * 0.10 +
            scores['location_score'] * 0.10 +
            scores['non_technical_skills_score'] * 0.05
        )
        
        # Generate summaries
        matching_skills = list(candidate_skills & demand_skills) if demand_skills else []
        
        candidate_summary_to_dm = f"{candidate.get('name')} is a {candidate.get('grade')} {candidate.get('work_profile')} with expertise in {candidate.get('specialization')}. "
        if matching_skills:
            candidate_summary_to_dm += f"Strong match in technical skills including {', '.join(matching_skills[:5])}. "
        candidate_summary_to_dm += f"Match score: {overall_score:.1f}/10."
        
        candidate_preparation_summary = f"Review your experience in {demand.get('work_profile')} and {demand.get('specialization')}. "
        if matching_skills:
            candidate_preparation_summary += f"Be prepared to discuss: {', '.join(matching_skills[:3])}. "
        candidate_preparation_summary += f"Focus on {demand.get('practice')} practices and {demand.get('english_level')} English communication."
        
        return {
            'demand_id': demand.get('demand_id'),
            'candidate_name': candidate.get('name'),
            'candidate_db_id': str(candidate.get('_id', candidate.get('id', ''))),
            'match_score': round(overall_score, 2),
            **{k: round(v, 2) for k, v in scores.items()},
            'candidate_summary_to_dm': candidate_summary_to_dm,
            'candidate_preparation_summary': candidate_preparation_summary,
            'synced_to_sheet': False
        }
    
    def find_all_matches(
        self,
        candidates: List[Dict[str, Any]],
        demands: List[Dict[str, Any]],
        threshold: float = 6.0
    ) -> List[Dict[str, Any]]:
        """Find all matches above threshold - multiple matches per candidate allowed"""
        
        all_matches = []
        
        print(f"\n🔍 Starting comprehensive matching...")
        print(f"Candidates: {len(candidates)}, Demands: {len(demands)}, Threshold: {threshold}")
        
        for candidate in candidates:
            candidate_name = candidate.get('name', 'Unknown')
            print(f"\n👤 Processing candidate: {candidate_name}")
            
            for demand in demands:
                demand_id = demand.get('demand_id', 'Unknown')
                print(f"  📋 Checking against demand: {demand_id}...", end=' ')
                
                match_result = self.calculate_comprehensive_match(candidate, demand)
                
                if match_result['match_score'] >= threshold:
                    print(f"✅ MATCH! Score: {match_result['match_score']:.1f}/10")
                    all_matches.append(match_result)
                else:
                    print(f"❌ Below threshold ({match_result['match_score']:.1f}/10)")
        
        print(f"\n🎯 Total matches found: {len(all_matches)}")
        return all_matches
