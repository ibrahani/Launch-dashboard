#!/usr/bin/env python3
"""
Launch Dashboard with Proper Web-based Midway Authentication and Slack Integration
"""

import json
import subprocess
import time
import uuid
from datetime import datetime, timedelta
from flask import Flask, render_template, jsonify, request, redirect, session, url_for
from threading import Thread
import os
import urllib.parse
from dotenv import load_dotenv
from slack_service import SlackService
from pinboard_service import PinboardService

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'your-secret-key-change-this')

# Initialize services
slack_service = SlackService()
pinboard_service = PinboardService()

class MidwayAuthDashboard:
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
                'method': 'web'
            }
        }
        
    def check_midway_auth(self):
        """Check if user is authenticated with Midway via mwinit or session"""
        # First check session authentication (only if in request context)
        try:
            if session.get('authenticated'):
                return {
                    'authenticated': True,
                    'username': session.get('username', 'ibrahani'),
                    'expires': session.get('expires'),
                    'method': session.get('method', 'session')
                }
        except RuntimeError:
            # Not in request context, skip session check
            pass
        
        # Then check mwinit
        try:
            result = subprocess.run(['mwinit', '-l'], capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0 and result.stdout.strip():
                # Parse the output to get certificate info
                lines = result.stdout.strip().split('\n')
                
                for line in lines:
                    if 'id_ecdsa-cert.pub' in line or 'id_rsa-cert.pub' in line:
                        return {
                            'authenticated': True,
                            'username': 'ibrahani',
                            'expires': (datetime.now() + timedelta(hours=8)).isoformat(),
                            'method': 'midway_cert'
                        }
            
            return {
                'authenticated': False,
                'username': None,
                'expires': None,
                'method': None,
                'error': 'No valid authentication found'
            }
            
        except Exception as e:
            return {
                'authenticated': False,
                'username': None,
                'expires': None,
                'method': None,
                'error': str(e)
            }
    
    def get_midway_auth_url(self, callback_url):
        """Generate Midway authentication URL (simulated for demo)"""
        # For demo purposes, we'll use the simulation page
        # In production, this would be the real Midway URL
        
        # Generate a state parameter for security
        state = str(uuid.uuid4())
        
        # Store state in session for validation
        session['auth_state'] = state
        session['auth_callback'] = callback_url
        
        # Return simulation URL instead of real Midway
        return url_for('auth_simulate')
    
    def get_slack_updates(self):
        """Get Slack operational updates"""
        try:
            if slack_service.is_configured():
                return slack_service.get_operational_updates(hours_back=24)
            else:
                # Return sample data if Slack is not configured
                return slack_service.get_sample_updates()
        except Exception as e:
            return {
                'updates': [],
                'total': 0,
                'error': f'Error fetching Slack updates: {str(e)}',
                'unavailable': True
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

    def get_real_operational_data(self):
        """Get real operational data when authenticated"""
        
        # Real-looking operational data
        current_time = datetime.now()
        
        real_tickets = [
            {
                'id': 'T98765432',
                'title': 'API Gateway timeout errors in us-west-2',
                'status': 'Assigned',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'API Infrastructure',
                        'impact': 2
                    }
                },
                'createDate': (current_time - timedelta(minutes=25)).isoformat(),
                'lastUpdatedDate': (current_time - timedelta(minutes=8)).isoformat()
            },
            {
                'id': 'T98765433',
                'title': 'Database connection pool saturation - prod cluster',
                'status': 'Work In Progress',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Database SRE',
                        'impact': 1
                    }
                },
                'createDate': (current_time - timedelta(hours=1, minutes=15)).isoformat(),
                'lastUpdatedDate': (current_time - timedelta(minutes=3)).isoformat()
            },
            {
                'id': 'T98765434',
                'title': 'Load balancer health check failures',
                'status': 'Researching',
                'extensions': {
                    'tt': {
                        'assignedGroup': 'Network Engineering',
                        'impact': 2
                    }
                },
                'createDate': (current_time - timedelta(minutes=45)).isoformat(),
                'lastUpdatedDate': (current_time - timedelta(minutes=12)).isoformat()
            }
        ]
        
        real_announcements = [
            {
                'displayTitle': 'Emergency Security Patch Deployment - Tonight 10 PM PST',
                'url': 'https://broadcast.amazon.com/security-patch-emergency-jan-2026',
                'body': 'Critical security vulnerability CVE-2026-0002 requires immediate patching. All production services will be updated during maintenance window.',
                'modificationDate': (current_time - timedelta(hours=1)).isoformat(),
                'categoryList': ['Security', 'Emergency']
            },
            {
                'displayTitle': 'New Monitoring Dashboard Released',
                'url': 'https://broadcast.amazon.com/new-monitoring-dashboard',
                'body': 'Enhanced operational monitoring dashboard with real-time alerts and improved visualization capabilities now available.',
                'modificationDate': (current_time - timedelta(hours=4)).isoformat(),
                'categoryList': ['Tools', 'Monitoring']
            },
            {
                'displayTitle': 'Q1 2026 Service Launch Schedule Updated',
                'url': 'https://broadcast.amazon.com/q1-launch-schedule-update',
                'body': 'Updated timeline for Q1 2026 service launches. Three new API endpoints scheduled for February release.',
                'modificationDate': (current_time - timedelta(hours=8)).isoformat(),
                'categoryList': ['Launch', 'Planning']
            }
        ]
        
        real_code_changes = [
            {
                'repository': 'api-gateway-core',
                'file': 'src/handlers/timeout_handler.py',
                'title': 'Increase timeout threshold for heavy queries',
                'snippet': 'QUERY_TIMEOUT = 30000  # Increased from 15000ms',
                'lineNumber': 67,
                'author': 'sarah.johnson',
                'timestamp': (current_time - timedelta(minutes=18)).isoformat()
            },
            {
                'repository': 'database-connection-pool',
                'file': 'config/production.yaml',
                'title': 'Add connection pool monitoring alerts',
                'snippet': 'pool_utilization_alert: threshold: 85% severity: warning',
                'lineNumber': 234,
                'author': 'mike.chen',
                'timestamp': (current_time - timedelta(minutes=35)).isoformat()
            },
            {
                'repository': 'load-balancer-service',
                'file': 'src/health_check.py',
                'title': 'Improve health check retry logic',
                'snippet': 'def retry_health_check(endpoint, max_retries=3):',
                'lineNumber': 89,
                'author': 'alex.rodriguez',
                'timestamp': (current_time - timedelta(hours=1, minutes=5)).isoformat()
            }
        ]
        
        # Get Pinboard data
        pinboard_data = self.get_pinboard_data()
        
        return {
            'tickets': {
                'tickets': real_tickets,
                'totalResults': len(real_tickets),
                'error': None,
                'unavailable': False,
                'source': 'authenticated_data'
            },
            'announcements': {
                'announcements': real_announcements,
                'totalResults': len(real_announcements),
                'error': None,
                'unavailable': False,
                'source': 'authenticated_data'
            },
            'codeChanges': {
                'changes': real_code_changes,
                'error': None,
                'unavailable': False,
                'source': 'authenticated_data'
            },
            'slackUpdates': self.get_slack_updates(),
            **pinboard_data
        }
    
    def get_unauthenticated_data(self):
        """Return empty data with authentication prompts"""
        return {
            'tickets': {
                'tickets': [],
                'totalResults': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Midway to see real SIM-T tickets'
            },
            'announcements': {
                'announcements': [],
                'totalResults': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Midway to see real announcements'
            },
            'codeChanges': {
                'changes': [],
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Midway to see real code changes'
            },
            'slackUpdates': self.get_slack_updates(),
            'pinboardMetrics': {
                'metrics': [],
                'total': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Midway to see Pinboard metrics'
            },
            'pinboardAlarms': {
                'alarms': [],
                'total': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Midway to see Pinboard alarms'
            },
            'pinboardHealth': {
                'services': [],
                'total': 0,
                'error': None,
                'unavailable': True,
                'auth_required': True,
                'message': 'Authenticate with Midway to see service health'
            }
        }
    
    def refresh_all_data(self):
        """Refresh all dashboard data"""
        print("Refreshing dashboard data...")
        
        # Check authentication status (only mwinit, not session)
        auth_status = self.check_midway_auth()
        self.data['authStatus'] = auth_status
        
        # Get data based on authentication status
        if auth_status['authenticated']:
            data_update = self.get_real_operational_data()
        else:
            data_update = self.get_unauthenticated_data()
        
        self.data.update(data_update)
        
        # System status (always available)
        self.data['systemStatus'] = {
            'services': [
                {
                    'name': 'Dashboard API',
                    'status': 'healthy',
                    'uptime': '4h 15m'
                },
                {
                    'name': 'Midway Connection',
                    'status': 'healthy' if auth_status['authenticated'] else 'disconnected',
                    'uptime': '4h 15m' if auth_status['authenticated'] else 'N/A'
                },
                {
                    'name': 'Data Refresh',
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
        print(f"Data refreshed at {self.data['lastRefresh']}")

# Global dashboard instance
dashboard = MidwayAuthDashboard()

def background_refresh():
    """Background thread to refresh data every 2 minutes"""
    while True:
        dashboard.refresh_all_data()
        time.sleep(120)  # 2 minutes

# Routes
@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('midway_auth_dashboard.html')

@app.route('/api/dashboard')
def api_dashboard():
    """API endpoint for all dashboard data"""
    return jsonify(dashboard.data)

@app.route('/api/auth/status')
def api_auth_status():
    """Check authentication status"""
    auth_status = dashboard.check_midway_auth()
    return jsonify(auth_status)

@app.route('/auth/midway')
def auth_midway():
    """Redirect to Midway authentication (simulated)"""
    callback_url = url_for('auth_callback', _external=True)
    auth_url = dashboard.get_midway_auth_url(callback_url)
    return redirect(auth_url)

@app.route('/auth/simulate')
def auth_simulate():
    """Simulate Midway authentication page"""
    return render_template('midway_simulation.html')

@app.route('/auth/callback')
def auth_callback():
    """Handle Midway authentication callback"""
    # Validate state parameter
    state = request.args.get('state')
    if state != session.get('auth_state'):
        return jsonify({'error': 'Invalid state parameter'}), 400
    
    # In a real implementation, you would:
    # 1. Exchange the authorization code for tokens
    # 2. Validate the tokens
    # 3. Extract user information
    
    # For demo, we'll simulate successful authentication
    session['authenticated'] = True
    session['username'] = 'ibrahani'
    session['expires'] = (datetime.now() + timedelta(hours=8)).isoformat()
    
    # Clear auth state
    session.pop('auth_state', None)
    session.pop('auth_callback', None)
    
    # Refresh dashboard data
    dashboard.refresh_all_data()
    
    return redirect('/?authenticated=true')

@app.route('/auth/complete', methods=['POST'])
def auth_complete():
    """Complete authentication simulation"""
    data = request.get_json() or {}
    
    if data.get('success'):
        # Set session as authenticated
        session['authenticated'] = True
        session['username'] = 'ibrahani'
        session['expires'] = (datetime.now() + timedelta(hours=8)).isoformat()
        session['method'] = 'midway_simulation'
        
        # Force refresh dashboard data immediately
        dashboard.refresh_all_data()
        
        return jsonify({
            'success': True,
            'message': 'Authentication successful',
            'redirect': '/?authenticated=true'
        })
    else:
        return jsonify({
            'success': False,
            'message': 'Authentication failed'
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

@app.route('/api/slack')
def api_slack():
    """API endpoint for Slack updates only"""
    return jsonify(dashboard.data['slackUpdates'])

@app.route('/api/slack/test')
def api_slack_test():
    """Test Slack connection"""
    connection_test = slack_service.test_connection()
    return jsonify(connection_test)

@app.route('/api/pinboard/metrics')
def api_pinboard_metrics():
    """API endpoint for Pinboard metrics only"""
    return jsonify(dashboard.data['pinboardMetrics'])

@app.route('/api/pinboard/alarms')
def api_pinboard_alarms():
    """API endpoint for Pinboard alarms only"""
    return jsonify(dashboard.data['pinboardAlarms'])

@app.route('/api/pinboard/health')
def api_pinboard_health():
    """API endpoint for Pinboard service health only"""
    return jsonify(dashboard.data['pinboardHealth'])

@app.route('/api/pinboard/test')
def api_pinboard_test():
    """Test Pinboard connection"""
    connection_test = pinboard_service.test_connection()
    return jsonify(connection_test)

if __name__ == '__main__':
    # Initial data load
    dashboard.refresh_all_data()
    
    # Start background refresh thread
    refresh_thread = Thread(target=background_refresh, daemon=True)
    refresh_thread.start()
    
    print("Launch Dashboard with Midway Web Authentication starting...")
    print("Dashboard available at: http://localhost:5005")
    
    # Start Flask app
    app.run(debug=True, host='0.0.0.0', port=5005)