"""
Corporate Email Service for Launch Dashboard
Uses Microsoft Graph API with device code flow - no Azure Portal access required
"""

import requests
import json
import os
import time
from datetime import datetime, timedelta
from urllib.parse import quote

class CorporateEmailService:
    def __init__(self):
        # Microsoft Graph API public client ID (no secret needed)
        self.client_id = "14d82eec-204b-4c2f-b7e0-296602ddecd9"  # Microsoft Graph Command Line Tools
        self.tenant_id = "common"  # Works for any tenant
        self.scope = "https://graph.microsoft.com/Mail.Read"
        
        self.graph_url = 'https://graph.microsoft.com/v1.0'
        self.access_token = None
        
    def start_device_code_flow(self):
        """Start device code authentication flow"""
        device_code_url = f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/devicecode"
        
        data = {
            'client_id': self.client_id,
            'scope': self.scope
        }
        
        try:
            response = requests.post(device_code_url, data=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error starting device code flow: {e}")
            return None
    
    def poll_for_token(self, device_code_data):
        """Poll for access token after user completes device code flow"""
        token_url = f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/token"
        
        data = {
            'grant_type': 'urn:ietf:params:oauth:grant-type:device_code',
            'client_id': self.client_id,
            'device_code': device_code_data['device_code']
        }
        
        interval = device_code_data.get('interval', 5)
        expires_in = device_code_data.get('expires_in', 900)
        start_time = time.time()
        
        while time.time() - start_time < expires_in:
            try:
                response = requests.post(token_url, data=data)
                token_data = response.json()
                
                if response.status_code == 200:
                    self.access_token = token_data.get('access_token')
                    return token_data
                elif token_data.get('error') == 'authorization_pending':
                    time.sleep(interval)
                    continue
                elif token_data.get('error') == 'slow_down':
                    interval += 5
                    time.sleep(interval)
                    continue
                else:
                    print(f"Token error: {token_data.get('error_description')}")
                    return None
                    
            except requests.exceptions.RequestException as e:
                print(f"Error polling for token: {e}")
                time.sleep(interval)
                continue
        
        print("Device code flow timed out")
        return None
    
    def search_launch_emails(self, days_back=7, max_results=20):
        """Search for launch-related emails using Microsoft Graph API"""
        if not self.access_token:
            return {
                'emails': [],
                'error': 'Not authenticated. Please complete device code authentication.',
                'auth_required': True,
                'device_code_required': True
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
            
            if response.status_code == 401:
                # Token expired
                self.access_token = None
                return {
                    'emails': [],
                    'error': 'Authentication expired. Please re-authenticate.',
                    'auth_required': True,
                    'device_code_required': True
                }
            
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
                'auth_required': False,
                'device_code_required': False
            }
            
        except requests.exceptions.RequestException as e:
            print(f"Error searching emails: {e}")
            return {
                'emails': [],
                'error': f'Error accessing corporate email: {str(e)}',
                'auth_required': False,
                'device_code_required': False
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