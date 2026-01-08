#!/usr/bin/env python3
"""
Launch Dashboard - Python Version
A simple web dashboard that displays SEV-2 tickets, launch announcements, and code changes
using Builder MCP integration.
"""

import json
import subprocess
import time
from datetime import datetime
from flask import Flask, render_template, jsonify, request, redirect, session
from threading import Thread
import os
from dotenv import load_dotenv
from simple_email_service import SimpleEmailService
from mock_email_service import MockEmailService
from mock_data_service import MockDataService
from proper_mcp_client import SimpleMCPClient

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'your-secret-key-change-this')

class DashboardData:
    def __init__(self):
        self.mcp = SimpleMCPClient()
        self.email_service = SimpleEmailService()
        self.mock_email_service = MockEmailService()
        self.mock_data_service = MockDataService()
        self.data = {
            'tickets': {'tickets': [], 'totalResults': 0, 'error': None},
            'announcements': {'announcements': [], 'totalResults': 0, 'error': None},
            'codeChanges': {'changes': [], 'error': None},
            'emails': {'emails': [], 'total': 0, 'error': None, 'auth_required': False},
            'lastRefresh': None
        }
        
    def get_sev2_tickets(self):
        """Fetch SEV-2 tickets from SIM-T"""
        params = {
            "action": "search-tickets",
            "input": {
                "currentSeverity": ["1", "2"],
                "status": ["Open", "Assigned", "Researching", "Work In Progress"],
                "responseFields": [
                    "id", "title", "status", "extensions.tt.assignedGroup",
                    "extensions.tt.impact", "createDate", "lastUpdatedDate", "description"
                ],
                "rows": 20,
                "sort": "lastUpdatedDate desc"
            }
        }
        
        result = self.mcp.call_tool_simple('TicketingReadActions', params)
        
        if 'error' in result:
            print(f"SIM-T Error: {result['error']}")
            return {
                'tickets': [],
                'totalResults': 0,
                'error': 'SIM-T data currently unavailable. Please visit t.corp.amazon.com for tickets.',
                'unavailable': True
            }
        
        # Handle different response formats
        if 'status' in result and result['status'] == 'error':
            print(f"SIM-T API Error: {result.get('error', 'Unknown error')}")
            return {
                'tickets': [],
                'totalResults': 0,
                'error': 'SIM-T data currently unavailable. Please visit t.corp.amazon.com for tickets.',
                'unavailable': True
            }
        
        # Extract tickets from response
        tickets = result.get('tickets', [])
        total_results = result.get('totalResults', len(tickets))
        
        return {
            'tickets': tickets,
            'totalResults': total_results,
            'error': None,
            'unavailable': False
        }
    
    def get_launch_announcements(self):
        """Fetch launch announcements from internal broadcasts"""
        params = {
            "domain": "BROADCAST",
            "query": "launch announcement",
            "pageSize": 15,
            "sortBy": "MODIFICATION_DATE",
            "sortOrder": "DESC"
        }
        
        result = self.mcp.call_tool_simple('InternalSearch', params)
        
        if 'error' in result:
            print(f"Internal Search Error: {result['error']}")
            return {
                'announcements': [],
                'totalResults': 0,
                'error': 'Internal announcements currently unavailable. Please visit broadcast.amazon.com for announcements.',
                'unavailable': True
            }
        
        # Handle the nested content structure
        content = result.get('content', {})
        results = content.get('results', [])
        total_results = content.get('totalResults', len(results))
        
        return {
            'announcements': results,
            'totalResults': total_results,
            'error': None,
            'unavailable': False
        }
    
    def get_code_changes(self):
        """Fetch recent code changes"""
        params = {
            "query": "launch OR release OR deploy",
            "searchType": "code"
        }
        
        result = self.mcp.call_tool_simple('InternalCodeSearch', params)
        
        if 'error' in result:
            print(f"Code Search Error: {result['error']}")
            return {
                'changes': [],
                'error': 'Code search currently unavailable. Please visit code.amazon.com for repository changes.',
                'unavailable': True
            }
        
        # Handle authentication errors specifically
        if 'content' in result:
            content = result['content']
            if 'status' in content and content['status'] == 'error':
                error_msg = content.get('error', 'Authentication required')
                if 'Unauthenticated' in error_msg or '401' in error_msg:
                    print(f"Code Search Authentication Error: {error_msg}")
                    return {
                        'changes': [],
                        'error': 'Code search requires authentication. Please visit code.amazon.com for repository changes.',
                        'unavailable': True
                    }
                else:
                    print(f"Code Search API Error: {error_msg}")
                    return {
                        'changes': [],
                        'error': 'Code search currently unavailable. Please visit code.amazon.com for repository changes.',
                        'unavailable': True
                    }
            
            # Extract results if available
            results = content.get('results', [])
            return {
                'changes': results[:10],  # Limit to 10 results
                'error': None,
                'unavailable': False
            }
        
        return {
            'changes': [],
            'error': 'Code search currently unavailable. Please visit code.amazon.com for repository changes.',
            'unavailable': True
        }
    
    def get_outlook_emails(self):
        """Fetch launch-related emails from Outlook or show unavailable message"""
        email_address = os.getenv('OUTLOOK_EMAIL')
        password = os.getenv('OUTLOOK_PASSWORD')
        
        # If email credentials are configured, try real email service
        if email_address and password and password != 'your-app-password-here':
            try:
                result = self.email_service.search_launch_emails()
                # If real email service fails, show unavailable message
                if result.get('error') or result.get('auth_required'):
                    return {
                        'emails': [],
                        'total': 0,
                        'error': 'Email data currently unavailable. Please visit outlook.com for emails.',
                        'auth_required': False,
                        'unavailable': True
                    }
                return result
            except Exception as e:
                return {
                    'emails': [],
                    'total': 0,
                    'error': 'Email data currently unavailable. Please visit outlook.com for emails.',
                    'auth_required': False,
                    'unavailable': True
                }
        else:
            # No credentials configured
            return {
                'emails': [],
                'total': 0,
                'error': 'Email not configured. Please visit outlook.com for emails.',
                'auth_required': True,
                'unavailable': True
            }
    
    def refresh_all_data(self):
        """Refresh all dashboard data"""
        print("Refreshing dashboard data...")
        
        try:
            self.data['tickets'] = self.get_sev2_tickets()
        except Exception as e:
            print(f"Error getting tickets: {e}")
            self.data['tickets'] = {
                'tickets': [],
                'totalResults': 0,
                'error': 'SIM-T data currently unavailable. Please visit t.corp.amazon.com for tickets.',
                'unavailable': True
            }
        
        try:
            self.data['announcements'] = self.get_launch_announcements()
        except Exception as e:
            print(f"Error getting announcements: {e}")
            self.data['announcements'] = {
                'announcements': [],
                'totalResults': 0,
                'error': 'Internal announcements currently unavailable. Please visit broadcast.amazon.com for announcements.',
                'unavailable': True
            }
        
        try:
            self.data['codeChanges'] = self.get_code_changes()
        except Exception as e:
            print(f"Error getting code changes: {e}")
            self.data['codeChanges'] = {
                'changes': [],
                'error': 'Code search currently unavailable. Please visit code.amazon.com for repository changes.',
                'unavailable': True
            }
        
        try:
            self.data['emails'] = self.get_outlook_emails()
        except Exception as e:
            print(f"Error getting emails: {e}")
            self.data['emails'] = {
                'emails': [],
                'total': 0,
                'error': 'Email data currently unavailable. Please visit outlook.com for emails.',
                'auth_required': False,
                'unavailable': True
            }
        
        self.data['lastRefresh'] = datetime.now().isoformat()
        print(f"Data refreshed at {self.data['lastRefresh']}")

# Global dashboard data instance
dashboard = DashboardData()

def background_refresh():
    """Background thread to refresh data every 5 minutes"""
    while True:
        dashboard.refresh_all_data()
        time.sleep(300)  # 5 minutes

# Routes
@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/dashboard')
def api_dashboard():
    """API endpoint for all dashboard data"""
    return jsonify(dashboard.data)

@app.route('/api/tickets')
def api_tickets():
    """API endpoint for tickets only"""
    return jsonify(dashboard.data['tickets'])

@app.route('/api/announcements')
def api_announcements():
    """API endpoint for announcements only"""
    return jsonify(dashboard.data['announcements'])

@app.route('/api/code-changes')
def api_code_changes():
    """API endpoint for code changes only"""
    return jsonify(dashboard.data['codeChanges'])

@app.route('/api/emails')
def api_emails():
    """API endpoint for Outlook emails only"""
    return jsonify(dashboard.data['emails'])

@app.route('/api/refresh')
def api_refresh():
    """Manual refresh endpoint"""
    dashboard.refresh_all_data()
    return jsonify({"status": "refreshed", "timestamp": dashboard.data['lastRefresh']})

# Email Authentication Routes (simplified)
@app.route('/auth/outlook')
def auth_outlook():
    """Show email setup instructions"""
    return jsonify({
        "message": "Email integration uses IMAP. Please configure OUTLOOK_EMAIL and OUTLOOK_PASSWORD in your .env file.",
        "instructions": [
            "1. Set OUTLOOK_EMAIL to your outlook.com email address",
            "2. Set OUTLOOK_PASSWORD to your app password (not regular password)",
            "3. Enable 2-factor authentication on your Microsoft account",
            "4. Generate an app password at account.microsoft.com",
            "5. Restart the dashboard"
        ]
    })

@app.route('/auth/callback')
def auth_callback():
    """Not needed for IMAP authentication"""
    return redirect('/')

@app.route('/auth/status')
def auth_status():
    """Check email configuration status"""
    email_configured = bool(os.getenv('OUTLOOK_EMAIL') and os.getenv('OUTLOOK_PASSWORD'))
    return jsonify({
        "authenticated": email_configured,
        "email": os.getenv('OUTLOOK_EMAIL') if email_configured else None,
        "method": "IMAP"
    })

if __name__ == '__main__':
    # Initial data load
    dashboard.refresh_all_data()
    
    # Start background refresh thread
    refresh_thread = Thread(target=background_refresh, daemon=True)
    refresh_thread.start()
    
    print("Launch Dashboard starting...")
    print("Dashboard will be available at: http://localhost:5000")
    
    # Start Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)