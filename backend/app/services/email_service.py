"""
Email Notification Service
Sends notifications to candidates about potential matches
"""

import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict, Any
from jinja2 import Template
from app.config import get_settings

settings = get_settings()


class EmailService:
    """Service for sending email notifications"""
    
    def __init__(self):
        self.smtp_host = settings.smtp_host
        self.smtp_port = settings.smtp_port
        self.smtp_user = settings.smtp_user
        self.smtp_password = settings.smtp_password
        self.email_from = settings.email_from
    
    async def send_match_notification(
        self,
        candidate_email: str,
        candidate_name: str,
        matches: List[Dict[str, Any]]
    ) -> bool:
        """Send notification to candidate about potential matches"""
        try:
            subject = "Exciting Opportunity: Potential Project Match"
            
            html_content = self._create_match_email_html(candidate_name, matches)
            text_content = self._create_match_email_text(candidate_name, matches)
            
            await self._send_email(
                to_email=candidate_email,
                subject=subject,
                html_content=html_content,
                text_content=text_content
            )
            
            return True
        except Exception as e:
            print(f"Error sending email to {candidate_email}: {e}")
            return False
    
    async def _send_email(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: str
    ):
        """Send email using SMTP"""
        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = self.email_from
        message["To"] = to_email
        
        # Add text and HTML parts
        part1 = MIMEText(text_content, "plain")
        part2 = MIMEText(html_content, "html")
        
        message.attach(part1)
        message.attach(part2)
        
        # Send email
        await aiosmtplib.send(
            message,
            hostname=self.smtp_host,
            port=self.smtp_port,
            username=self.smtp_user,
            password=self.smtp_password,
            start_tls=True
        )
    
    def _create_match_email_html(
        self,
        candidate_name: str,
        matches: List[Dict[str, Any]]
    ) -> str:
        """Create HTML email content"""
        template = Template("""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {
            font-family: Arial, sans-serif;
            line-height: 1.6;
            color: #333;
        }
        .container {
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
        }
        .header {
            background-color: #4CAF50;
            color: white;
            padding: 20px;
            text-align: center;
            border-radius: 5px 5px 0 0;
        }
        .content {
            background-color: #f9f9f9;
            padding: 20px;
            border: 1px solid #ddd;
        }
        .match-item {
            background-color: white;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #4CAF50;
            border-radius: 3px;
        }
        .score {
            font-weight: bold;
            color: #4CAF50;
            font-size: 18px;
        }
        .footer {
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 New Project Opportunity!</h1>
        </div>
        <div class="content">
            <p>Dear {{ name }},</p>
            
            <p>Great news! We've identified potential project opportunities that match your skills and experience.</p>
            
            <p><strong>Be well prepared with your skillsets - you might have an interview in the upcoming week!</strong></p>
            
            <h3>Matched Projects ({{ match_count }}):</h3>
            
            {% for match in matches %}
            <div class="match-item">
                <h4>{{ match.project_name or 'Project Opportunity' }}</h4>
                <p class="score">Match Score: {{ match.match_score }}/10</p>
                <p><small>{{ match.reasoning }}</small></p>
            </div>
            {% endfor %}
            
            <p style="margin-top: 20px;">
                Please review your skills and be ready to discuss your experience in these areas. 
                Our team will reach out to you soon with more details.
            </p>
            
            <p>Good luck!</p>
        </div>
        <div class="footer">
            <p>This is an automated notification from the Project Assignment System.</p>
        </div>
    </div>
</body>
</html>
        """)
        
        return template.render(
            name=candidate_name,
            matches=matches[:5],  # Show top 5 matches
            match_count=len(matches)
        )
    
    def _create_match_email_text(
        self,
        candidate_name: str,
        matches: List[Dict[str, Any]]
    ) -> str:
        """Create plain text email content"""
        text = f"Dear {candidate_name},\n\n"
        text += "Great news! We've identified potential project opportunities that match your skills and experience.\n\n"
        text += "Be well prepared with your skillsets - you might have an interview in the upcoming week!\n\n"
        text += f"Matched Projects ({len(matches)}):\n\n"
        
        for i, match in enumerate(matches[:5], 1):
            text += f"{i}. {match.get('project_name', 'Project Opportunity')}\n"
            text += f"   Match Score: {match['match_score']}/10\n"
            text += f"   {match['reasoning']}\n\n"
        
        text += "Please review your skills and be ready to discuss your experience in these areas.\n"
        text += "Our team will reach out to you soon with more details.\n\n"
        text += "Good luck!\n\n"
        text += "---\n"
        text += "This is an automated notification from the Project Assignment System."
        
        return text

