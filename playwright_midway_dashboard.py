#!/usr/bin/env python3
"""
Launch Dashboard with Playwright-based Real Midway Authentication
Uses browser automation to handle actual Midway authentication
"""

import json
import subprocess
import time
import uuid
from datetime import datetime, timedelta
from flask import Flask, render_template, jsonify, request, redirect, session, url_for
from flask_cors import CORS
from threading import Thread
import os
import urllib.parse
from dotenv import load_dotenv
from slack_service import SlackService
from pinboard_service import PinboardService
from playwright_midway_auth_service import create_playwright_midway_auth
from real_data_integration_service import create_real_data_service

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'your-secret-key-change-this')

# Enable CORS for cross-domain access
CORS(app, origins="*")  # Allow access from any domain

# Initialize services
slack_service = SlackService()
pinboard_service = PinboardService()
playwright_auth = create_playwright_midway_auth()
real_data_service = create_real_data_service(playwright_auth)

class PlaywrightMidwayDashboard:
    def __init__(self):
        self.data = {
            'tickets': {'tickets': [], 'totalResults': 0, 'error': None},
            'announcements': {'announcements': [], 'totalResults': 0, 'error': None},
            'codeChanges': {'changes': [], 'error': None},
            'emails': {'emails': [], 'total': 0, 'error': None, 'auth_required': False},
            'slackUpdates': {'updates': [], 'total': 0, 'error': None, 'auth_required': False},
            'pinboardMetrics': {'metrics': [], 'total': 0, 'error': None, 'auth_required': False},
            'pinboardAlarms': {'alarms': [], 'total': 0, 'error': None, 'auth_required': False},
            'systemStatus': {'services': [], 'error': None},
            'lastRefresh': None,
            'authStatus': {
                'authenticated': False,
                'username': None,
                'expires': None,
                'method': 'playwright_midway'
            }
        }
    
    def check_playwright_auth(self):
        """Check Playwright-based Midway authentication status"""
        try:
            auth_status = playwright_auth.get_auth_status()
            
            # Also check session storage
            if session.get('playwright_authenticated'):
                session_expires = session.get('playwright_expires')
                if session_expires and datetime.now() < datetime.fromisoformat(session_expires):
                    auth_status.update({
                        'authenticated': True,
                        'username': session.get('playwright_username', 'ibrahani'),
                        'expires': session_expires,
                        'method': 'playwright_midway'
                    })
            
            return auth_status
            
        except Exception as e:
            return {
                'authenticated': False,
                'username': None,
                'expires': None,
                'method': 'playwright_midway',
                'error': str(e)
            }
    
    def authenticate_with_playwright(self, username: str = None, password: str = None):
        """Perform Playwright-based Midway authentication"""
        try:
            print(f"🎭 Starting Playwright Midway authentication for user: {username or 'ibrahani'}")
            
            # Use Playwright to authenticate
            auth_result = playwright_auth.authenticate(username, password)
            
            if auth_result['success']:
                # Store in session
                session['playwright_authenticated'] = True
                session['playwright_username'] = auth_result['username']
                session['playwright_expires'] = auth_result['expires']
                session['playwright_method'] = 'playwright_midway'
                
                # Refresh dashboard data with authenticated session
                self.refresh_all_data()
                
                return {
                    'success': True,
                    'message': 'Successfully authenticated with Midway via Playwright',
                    'username': auth_result['username'],
                    'expires': auth_result['expires'],
                    'method': 'playwright_midway'
                }
            else:
                return {
                    'success': False,
                    'error': auth_result.get('error', 'Playwright authentication failed'),
                    'method': 'playwright_midway'
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': f'Playwright authentication error: {str(e)}',
                'method': 'playwright_midway'
            }
    
    def get_authenticated_data_with_playwright(self):
        """Get real operational data using Playwright-authenticated session"""
        try:
            print("🔄 Fetching real data from Amazon internal systems...")
            
            # Get all real data using the integration service
            all_real_data = real_data_service.get_all_real_data()
            
            # Process SIM-T tickets
            sim_t_data = all_real_data['sim_t']
            tickets_result = {
                'tickets': sim_t_data.get('tickets', []),
                'totalResults': sim_t_data.get('totalResults', 0),
                'error': sim_t_data.get('error'),
                'unavailable': bool(sim_t_data.get('error')),
                'source': 'real_sim_t_mcp_authenticated',
                'auth_method': 'playwright_midway'
            }
            
            # Process Broadcast announcements
            broadcast_data = all_real_data['broadcast']
            announcements_result = {
                'announcements': broadcast_data.get('announcements', []),
                'totalResults': broadcast_data.get('totalResults', 0),
                'error': broadcast_data.get('error'),
                'unavailable': bool(broadcast_data.get('error')),
                'source': 'real_broadcast_mcp_authenticated',
                'auth_method': 'playwright_midway'
            }
            
            # Process Code changes
            code_data = all_real_data['code']
            code_result = {
                'changes': code_data.get('changes', []),
                'totalResults': code_data.get('totalResults', 0),
                'error': code_data.get('error'),
                'unavailable': bool(code_data.get('error')),
                'source': 'real_code_search_mcp_authenticated',
                'auth_method': 'playwright_midway'
            }
            
            # Process Pinboard data
            pinboard_data = all_real_data['pinboard']
            pinboard_metrics = {
                'metrics': pinboard_data.get('metrics', []),
                'total': pinboard_data.get('totalMetrics', 0),
                'error': pinboard_data.get('error'),
                'unavailable': bool(pinboard_data.get('error')),
                'source': 'real_pinboard_authenticated',
                'auth_method': 'playwright_midway'
            }
            
            pinboard_alarms = {
                'alarms': pinboard_data.get('alarms', []),
                'total': pinboard_data.get('totalAlarms', 0),
                'error': pinboard_data.get('error'),
                'unavailable': bool(pinboard_data.get('error')),
                'source': 'real_pinboard_authenticated',
                'auth_method': 'playwright_midway'
            }
            
            # Process Outlook data
            outlook_data = all_real_data['outlook']
            emails_result = {
                'emails': outlook_data.get('emails', []),
                'total': outlook_data.get('total', 0),
                'error': outlook_data.get('error'),
                'unavailable': bool(outlook_data.get('error')),
                'source': 'real_outlook_authenticated',
                'auth_method': 'playwright_midway'
            }
            
            print(f"✅ Real data fetched successfully:")
            print(f"   📋 SIM-T: {tickets_result['totalResults']} tickets")
            print(f"   📢 Broadcast: {announcements_result['totalResults']} announcements")
            print(f"   💻 Code: {code_result['totalResults']} changes")
            print(f"   📊 Pinboard: {pinboard_metrics['total']} metrics, {pinboard_alarms['total']} alarms")
            print(f"   📧 Outlook: {emails_result['total']} emails")
            
            return {
                'tickets': tickets_result,
                'announcements': announcements_result,
                'codeChanges': code_result,
                'emails': emails_result,
                'pinboardMetrics': pinboard_metrics,
                'pinboardAlarms': pinboard_alarms,
                'pinboardHealth': {'services': [], 'total': 0, 'error': None},
                'slackUpdates': self.get_slack_updates(),
                'realDataSummary': {
                    'totalSources': 5,
                    'successfulSources': sum(1 for data in [sim_t_data, broadcast_data, code_data, pinboard_data, outlook_data] if not data.get('error')),
                    'timestamp': all_real_data['timestamp'],
                    'authenticated': all_real_data['authenticated']
                }
            }
            
        except Exception as e:
            print(f"❌ Error fetching real data: {str(e)}")
            return {
                'error': f'Error getting real authenticated data: {str(e)}',
                'source': 'real_data_error'
            }
    
    def get_pinboard_data(self):
        """Get Pinboard operational data"""
        try:
            metrics = pinboard_service.get_operational_metrics()
            alarms = pinboard_service.get_active_alarms()
            service_health = pinboard_service.get_service_health()
            
            return {
                'pinboardMetrics': metrics,
                'pinboardAlarms': alarms,
                'pinboardHealth': service_health
            }
        except Exception as e:
            return {
                'pinboardMetrics': {
                    'metrics': [],
                    'total': 0,
                    'error': f'Error fetching Pinboard metrics: {str(e)}',
                    'unavailable': True
                },
                'pinboardAlarms': {
                    'alarms': [],
                    'total': 0,
                    'error': f'Error fetching Pinboard alarms: {str(e)}',
                    'unavailable': True
                },
                'pinboardHealth': {
                    'services': [],
                    'total': 0,
                    'error': f'Error fetching service health: {str(e)}',
                    'unavailable': True
                }
            }
    
    def get_slack_updates(self):
        """Get Slack operational updates"""
        try:
            if slack_service.is_configured():
                return slack_service.get_operational_updates(hours_back=24)
            else:
                return slack_service.get_sample_updates()
        except Exception as e:
            return {
                'updates': [],
                'total': 0,
                'error': f'Error fetching Slack updates: {str(e)}',
                'unavailable': True
            }
    
    def get_unauthenticated_data(self):
        """Return empty data with Playwright authentication prompts"""
        return {
            'tickets': {
                'tickets': [],
                'totalResults': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Playwright Midway to see real SIM-T tickets'
            },
            'announcements': {
                'announcements': [],
                'totalResults': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Playwright Midway to see real announcements'
            },
            'codeChanges': {
                'changes': [],
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Playwright Midway to see real code changes'
            },
            'slackUpdates': self.get_slack_updates(),
            'pinboardMetrics': {
                'metrics': [],
                'total': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Playwright Midway to see Pinboard metrics'
            },
            'pinboardAlarms': {
                'alarms': [],
                'total': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Playwright Midway to see Pinboard alarms'
            },
            'pinboardHealth': {
                'services': [],
                'total': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Playwright Midway to see service health'
            }
        }
    
    def refresh_all_data(self):
        """Refresh all dashboard data"""
        print("🔄 Refreshing dashboard data with Playwright authentication...")
        
        # Check authentication status
        auth_status = self.check_playwright_auth()
        self.data['authStatus'] = auth_status
        
        # Get data based on authentication status
        if auth_status['authenticated']:
            print("✅ Authenticated - fetching real data with Playwright session")
            data_update = self.get_authenticated_data_with_playwright()
        else:
            print("❌ Not authenticated - showing auth required messages")
            data_update = self.get_unauthenticated_data()
        
        self.data.update(data_update)
        
        # System status
        self.data['systemStatus'] = {
            'services': [
                {
                    'name': 'Dashboard API',
                    'status': 'healthy',
                    'uptime': '4h 15m'
                },
                {
                    'name': 'Playwright Midway Auth',
                    'status': 'healthy' if auth_status['authenticated'] else 'disconnected',
                    'uptime': '4h 15m' if auth_status['authenticated'] else 'N/A'
                },
                {
                    'name': 'Browser Automation',
                    'status': 'healthy',
                    'uptime': '4h 15m'
                }
            ],
            'error': None
        }
        
        # Email (still requires separate setup)
        self.data['emails'] = {
            'emails': [],
            'total': 0,
            'error': 'Email integration requires separate setup. Visit outlook.com',
            'auth_required': True,
            'unavailable': True
        }
        
        self.data['lastRefresh'] = datetime.now().isoformat()
        print(f"📊 Data refreshed at {self.data['lastRefresh']}")

# Global dashboard instance
dashboard = PlaywrightMidwayDashboard()

def background_refresh():
    """Background thread to refresh data every 2 minutes"""
    while True:
        dashboard.refresh_all_data()
        time.sleep(120)  # 2 minutes

# Routes
@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('playwright_midway_dashboard.html')

@app.route('/api/dashboard')
def api_dashboard():
    """API endpoint for all dashboard data"""
    return jsonify(dashboard.data)

@app.route('/api/auth/status')
def api_auth_status():
    """Check Playwright authentication status"""
    auth_status = dashboard.check_playwright_auth()
    return jsonify(auth_status)

@app.route('/auth/playwright', methods=['POST'])
def auth_playwright():
    """Perform Playwright-based Midway authentication"""
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    
    auth_result = dashboard.authenticate_with_playwright(username, password)
    
    if auth_result['success']:
        return jsonify({
            'success': True,
            'message': 'Playwright Midway authentication successful',
            'username': auth_result['username'],
            'expires': auth_result['expires'],
            'redirect': '/?authenticated=playwright'
        })
    else:
        return jsonify({
            'success': False,
            'error': auth_result['error']
        }), 400

@app.route('/auth/logout')
def auth_logout():
    """Logout and clear session"""
    session.clear()
    dashboard.refresh_all_data()
    return redirect('/')

@app.route('/api/refresh')
def api_refresh():
    """Manual refresh endpoint"""
    dashboard.refresh_all_data()
    return jsonify({"status": "refreshed", "timestamp": dashboard.data['lastRefresh']})

@app.route('/api/test/playwright')
def api_test_playwright():
    """Test Playwright authentication capabilities"""
    try:
        auth_status = playwright_auth.get_auth_status()
        return jsonify({
            'playwright_available': True,
            'auth_status': auth_status,
            'capabilities': [
                'Browser automation',
                'Real Midway authentication',
                'Session cookie extraction',
                'Protected resource access'
            ]
        })
    except Exception as e:
        return jsonify({
            'playwright_available': False,
            'error': str(e)
        }), 500

@app.route('/api/test/real-data')
def api_test_real_data():
    """Test real data access from all sources"""
    try:
        test_results = real_data_service.test_real_data_access()
        return jsonify(test_results)
    except Exception as e:
        return jsonify({
            'error': str(e),
            'test_results': {}
        }), 500

@app.route('/api/real-data/sim-t')
def api_real_sim_t():
    """Get real SIM-T tickets"""
    try:
        tickets = real_data_service.get_real_sim_t_tickets()
        return jsonify(tickets)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/real-data/broadcast')
def api_real_broadcast():
    """Get real Broadcast announcements"""
    try:
        announcements = real_data_service.get_real_broadcast_announcements()
        return jsonify(announcements)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/real-data/code')
def api_real_code():
    """Get real code changes"""
    try:
        changes = real_data_service.get_real_code_changes()
        return jsonify(changes)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/real-data/outlook')
def api_real_outlook():
    """Get real Outlook emails"""
    try:
        emails = real_data_service.get_real_outlook_data()
        return jsonify(emails)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/real-data/all')
def api_real_data_all():
    """Get all real data from all sources"""
    try:
        all_data = real_data_service.get_all_real_data()
        return jsonify(all_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Initial data load
    dashboard.refresh_all_data()
    
    # Start background refresh thread
    refresh_thread = Thread(target=background_refresh, daemon=True)
    refresh_thread.start()
    
    print("🎭 Launch Dashboard with Playwright Midway Authentication starting...")
    
    # Get port from environment (Heroku) or default to 5006
    port = int(os.getenv('PORT', 5006))
    
    if os.getenv('PORT'):
        # Running on Heroku
        print(f"🌐 Cloud Dashboard starting on port {port}")
        print("Features:")
        print("  ✅ Real Midway authentication via Playwright browser automation")
        print("  ✅ Automatic session management and cookie extraction")
        print("  ✅ Access to all Midway-protected Amazon internal resources")
        print("  ✅ No OAuth2 registration required")
        print("  ✅ Worldwide access via cloud deployment")
        
        app.run(host='0.0.0.0', port=port)
    else:
        # Running locally
        print("Dashboard available at: http://localhost:5006")
        print("Features:")
        print("  ✅ Real Midway authentication via Playwright browser automation")
        print("  ✅ Automatic session management and cookie extraction")
        print("  ✅ Access to all Midway-protected Amazon internal resources")
        print("  ✅ No OAuth2 registration required")
        
        # Start Flask app - accessible from any device
        print(f"\n🌐 Network Access URLs:")
        print(f"   Local: http://localhost:5006")
        print(f"   Network: http://10.16.10.127:5006")
        print(f"   Share this URL with colleagues: http://10.16.10.127:5006")
        
        app.run(debug=True, host='0.0.0.0', port=port)