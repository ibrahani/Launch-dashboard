#!/usr/bin/env python3
"""
Debug the dashboard data loading to see what's actually happening
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from app import DashboardData
import json

def debug_dashboard():
    """Debug each data source individually"""
    print("🔍 Debugging Dashboard Data Loading...")
    print("=" * 50)
    
    dashboard = DashboardData()
    
    print("\n1. Testing SEV-2 Tickets...")
    try:
        tickets_result = dashboard.get_sev2_tickets()
        print(f"   Result keys: {list(tickets_result.keys())}")
        print(f"   Error: {tickets_result.get('error')}")
        print(f"   Tickets count: {len(tickets_result.get('tickets', []))}")
        print(f"   Unavailable: {tickets_result.get('unavailable')}")
        if tickets_result.get('error'):
            print(f"   Full result: {json.dumps(tickets_result, indent=2)}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n2. Testing Launch Announcements...")
    try:
        announcements_result = dashboard.get_launch_announcements()
        print(f"   Result keys: {list(announcements_result.keys())}")
        print(f"   Error: {announcements_result.get('error')}")
        print(f"   Announcements count: {len(announcements_result.get('announcements', []))}")
        print(f"   Unavailable: {announcements_result.get('unavailable')}")
        if announcements_result.get('error'):
            print(f"   Full result: {json.dumps(announcements_result, indent=2)}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n3. Testing Code Changes...")
    try:
        code_result = dashboard.get_code_changes()
        print(f"   Result keys: {list(code_result.keys())}")
        print(f"   Error: {code_result.get('error')}")
        print(f"   Changes count: {len(code_result.get('changes', []))}")
        print(f"   Unavailable: {code_result.get('unavailable')}")
        if code_result.get('error'):
            print(f"   Full result: {json.dumps(code_result, indent=2)}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n4. Testing Email...")
    try:
        email_result = dashboard.get_outlook_emails()
        print(f"   Result keys: {list(email_result.keys())}")
        print(f"   Error: {email_result.get('error')}")
        print(f"   Emails count: {len(email_result.get('emails', []))}")
        print(f"   Auth required: {email_result.get('auth_required')}")
        print(f"   Unavailable: {email_result.get('unavailable')}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n5. Testing Full Refresh...")
    try:
        dashboard.refresh_all_data()
        print(f"   Dashboard data keys: {list(dashboard.data.keys())}")
        print(f"   Last refresh: {dashboard.data.get('lastRefresh')}")
        
        # Check each section
        for section in ['tickets', 'announcements', 'codeChanges', 'emails']:
            section_data = dashboard.data.get(section, {})
            print(f"   {section}: error={section_data.get('error')}, unavailable={section_data.get('unavailable')}")
            
    except Exception as e:
        print(f"   Exception: {e}")

if __name__ == "__main__":
    debug_dashboard()