#!/usr/bin/env python3
"""
Production Deployment Configuration for Launch Dashboard
Makes the dashboard accessible from any device/domain
"""

import os
from flask import Flask
from flask_cors import CORS

def create_production_app():
    """Create Flask app configured for production deployment"""
    
    app = Flask(__name__)
    
    # Enable CORS for cross-domain access
    CORS(app, origins="*")  # Allow access from any domain
    
    # Production configuration
    app.config.update(
        # Security
        SECRET_KEY=os.getenv('SECRET_KEY', 'change-this-in-production'),
        SESSION_COOKIE_SECURE=True,  # HTTPS only
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE='Lax',
        
        # Performance
        SEND_FILE_MAX_AGE_DEFAULT=31536000,  # 1 year cache
        
        # Production settings
        ENV='production',
        DEBUG=False,
        TESTING=False
    )
    
    return app

# Production deployment options
DEPLOYMENT_OPTIONS = {
    
    # Option 1: Simple Network Access (Local Network)
    "local_network": {
        "description": "Make accessible to anyone on your office/home network",
        "host": "0.0.0.0",  # Listen on all network interfaces
        "port": 5006,
        "ssl_context": None,
        "access_url": "http://YOUR_COMPUTER_IP:5006",
        "pros": [
            "Quick setup - just change host setting",
            "Works immediately on local network",
            "No external dependencies"
        ],
        "cons": [
            "Only works on same network (office/home)",
            "Need to know computer's IP address",
            "Not accessible from internet"
        ],
        "setup_steps": [
            "1. Change host from 'localhost' to '0.0.0.0'",
            "2. Find your computer's IP address",
            "3. Share http://YOUR_IP:5006 with colleagues"
        ]
    },
    
    # Option 2: Cloud Deployment (Internet Access)
    "cloud_deployment": {
        "description": "Deploy to cloud for worldwide access",
        "platforms": {
            "heroku": {
                "url": "https://your-dashboard.herokuapp.com",
                "cost": "Free tier available",
                "setup_time": "15 minutes"
            },
            "aws": {
                "url": "https://your-dashboard.amazonaws.com", 
                "cost": "$5-20/month",
                "setup_time": "30 minutes"
            },
            "digital_ocean": {
                "url": "https://your-dashboard.digitalocean.com",
                "cost": "$5/month",
                "setup_time": "20 minutes"
            }
        },
        "pros": [
            "Accessible from anywhere in the world",
            "Professional HTTPS URLs",
            "Automatic scaling and backups",
            "Mobile-friendly access"
        ],
        "cons": [
            "Requires cloud account setup",
            "Monthly hosting costs",
            "Need domain name (optional)"
        ]
    },
    
    # Option 3: Corporate Server (Enterprise)
    "corporate_server": {
        "description": "Deploy on Amazon's internal infrastructure",
        "options": [
            "Amazon EC2 instance",
            "Internal Kubernetes cluster", 
            "Corporate web server"
        ],
        "access_url": "https://launch-dashboard.corp.amazon.com",
        "pros": [
            "Integrated with corporate network",
            "Enhanced security and compliance",
            "Professional internal URL",
            "IT support and maintenance"
        ],
        "cons": [
            "Requires IT approval and setup",
            "Corporate deployment process",
            "May take longer to implement"
        ]
    }
}

def get_computer_ip():
    """Get the computer's IP address for local network access"""
    import socket
    try:
        # Connect to a remote address to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "Unable to determine IP"

def create_production_dashboard():
    """Create production-ready dashboard configuration"""
    
    print("🚀 Production Dashboard Configuration")
    print("=" * 50)
    
    # Get current IP for local network option
    computer_ip = get_computer_ip()
    
    print(f"\n📍 Current Computer IP: {computer_ip}")
    print(f"📍 Current Access: http://localhost:5006 (you only)")
    print(f"📍 Local Network Access: http://{computer_ip}:5006 (office/home network)")
    
    print(f"\n🌐 Deployment Options:")
    
    for option_name, config in DEPLOYMENT_OPTIONS.items():
        print(f"\n{option_name.upper().replace('_', ' ')}")
        print(f"Description: {config['description']}")
        
        if 'pros' in config:
            print("Pros:")
            for pro in config['pros']:
                print(f"  ✅ {pro}")
        
        if 'cons' in config:
            print("Cons:")
            for con in config['cons']:
                print(f"  ⚠️ {con}")
    
    return {
        'computer_ip': computer_ip,
        'deployment_options': DEPLOYMENT_OPTIONS,
        'recommended_option': 'local_network' if computer_ip != "Unable to determine IP" else 'cloud_deployment'
    }

if __name__ == '__main__':
    config = create_production_dashboard()
    
    print(f"\n🎯 RECOMMENDED: {config['recommended_option'].replace('_', ' ').title()}")
    
    if config['computer_ip'] != "Unable to determine IP":
        print(f"\n🔧 QUICK SETUP (Local Network Access):")
        print(f"1. Change host='localhost' to host='0.0.0.0' in your dashboard")
        print(f"2. Share this URL with colleagues: http://{config['computer_ip']}:5006")
        print(f"3. Anyone on your network can access the dashboard!")
    
    print(f"\n📚 For detailed setup instructions, see the deployment guide below.")