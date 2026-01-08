"""
Outlook Service for Launch Dashboard
Integrates with Microsoft Graph API to fetch launch-related emails
"""

import requests
import json
import os
from datetime import datetime, timedelta
from urllib.parse import quote

class OutlookService:
    def __init__(self):
        self.client_id = os.getenv('AZURE_CLIENT_ID')
        self.client_secret = os.getenv('AZURE_CLIENT_SECRET')
        self.tenant_id = os.getenv('AZURE_TENANT_ID', 'common')  # Use 'common' for personal accounts
        self.redirect_uri = os.getenv('AZURE_REDIRECT_URI', 'http://localhost:5000/auth/callback')
        
        self.graph_url = 'https://graph.microsoft.com/v1.0'
        self.access_token = None
        
    def get_auth_url(self):
        """Generate Microsoft OAuth2 authorization URL"""
        if not self.client_id:
            return None
            
        scopes = 'Mail.Read Mail.ReadBasic User.Read'
        auth_url = (
            f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/authorize?"
            f"client_id={self.client_id}&"
            f"response_type=code&"
            f"redirect_uri={quote(self.redirect_uri)}&"
            f"scope={quote(scopes)}&"
            f"response_mode=query"
        )
        return auth_url
    
    def get_access_token_from_code(self, auth_code):
        """Exchange authorization code for access token"""
        if not all([self.client_id, self.client_secret]):
            return None
            
        token_url = f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/token"
        
        data = {
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'code': auth_code,
            'redirect_uri': self.redirect_uri,
            'grant_type': 'authorization_code',
            'scope': 'Mail.Read Mail.ReadBasic User.Read'
        }
        
        try:
            response = requests.post(token_url, data=data)
            response.raise_for_status()
            token_data = response.json()
            self.access_token = token_data.get('access_token')
            return token_data
        except requests.exceptions.RequestException as e:
            print(f"Error getting access token: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            return None
    
    def search_launch_emails(self, days_back=7, max_results=20):
        """Search for launch-related emails"""
        if not self.access_token:
            return {
                'emails': [],
                'error': 'Not authenticated with Outlook',
                'auth_required': True
            }
        
        # Calculate date range
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days_back)
        
        # Search query for launch-related emails
        search_terms = [
            'launch announcement',
            'product launch',
            'feature launch',
            'service launch',
            'release announcement',
            'go live',
            'deployment notification'
        ]
        
        search_query = ' OR '.join([f'"{term}"' for term in search_terms])
        
        # Microsoft Graph API search parameters
        params = {
            '$search': f'"{search_query}"',
            '$filter': f"receivedDateTime ge {start_date.isoformat()}Z",
            '$orderby': 'receivedDateTime desc',
            '$top': max_results,
            '$select': 'id,subject,from,receivedDateTime,bodyPreview,importance,hasAttachments'
        }
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        try:
            response = requests.get(
                f"{self.graph_url}/me/messages",
                headers=headers,
                params=params
            )
            response.raise_for_status()
            
            data = response.json()
            emails = data.get('value', [])
            
            # Format emails for dashboard
            formatted_emails = []
            for email in emails:
                formatted_emails.append({
                    'id': email.get('id'),
                    'subject': email.get('subject', 'No Subject'),
                    'from': email.get('from', {}).get('emailAddress', {}).get('name', 'Unknown Sender'),
                    'fromEmail': email.get('from', {}).get('emailAddress', {}).get('address', ''),
                    'receivedDateTime': email.get('receivedDateTime'),
                    'bodyPreview': email.get('bodyPreview', ''),
                    'importance': email.get('importance', 'normal'),
                    'hasAttachments': email.get('hasAttachments', False)
                })
            
            return {
                'emails': formatted_emails,
                'total': len(formatted_emails),
                'error': None,
                'auth_required': False
            }
            
        except requests.exceptions.RequestException as e:
            print(f"Error searching emails: {e}")
            return {
                'emails': [],
                'error': f'Error accessing Outlook: {str(e)}',
                'auth_required': False
            }
    
    def get_user_info(self):
        """Get current user information"""
        if not self.access_token:
            return None
            
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        try:
            response = requests.get(f"{self.graph_url}/me", headers=headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error getting user info: {e}")
            return None