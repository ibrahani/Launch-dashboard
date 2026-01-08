#!/usr/bin/env python3
"""
Test script to debug dashboard issues
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from app import DashboardData
import json

def test_dashboard():
    print("🔍 Testing Dashboard Components...")
    
    dashboard = DashboardData()
    
    print("\n1. Testing SIM-T tickets...")
    try:
        tickets = dashboard.get_sev2_tickets()
        print(f"   Result: {len(tickets.get('tickets', []))} tickets, Error: {tickets.get('error')}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n2. Testing announcements...")
    try:
        announcements = dashboard.get_launch_announcements()
        print(f"   Result: {len(announcements.get('announcements', []))} announcements, Error: {announcements.get('error')}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n3. Testing code changes...")
    try:
        code_changes = dashboard.get_code_changes()
        print(f"   Result: {len(code_changes.get('changes', []))} changes, Error: {code_changes.get('error')}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n4. Testing emails...")
    try:
        emails = dashboard.get_outlook_emails()
        print(f"   Result: {len(emails.get('emails', []))} emails, Error: {emails.get('error')}")
    except Exception as e:
        print(f"   Exception: {e}")
    
    print("\n5. Testing full refresh...")
    try:
        dashboard.refresh_all_data()
        print(f"   Success! Last refresh: {dashboard.data.get('lastRefresh')}")
        
        # Print summary
        print(f"\n📊 Dashboard Summary:")
        print(f"   Tickets: {len(dashboard.data['tickets']['tickets'])} (Error: {dashboard.data['tickets'].get('error')})")
        print(f"   Announcements: {len(dashboard.data['announcements']['announcements'])} (Error: {dashboard.data['announcements'].get('error')})")
        print(f"   Code Changes: {len(dashboard.data['codeChanges']['changes'])} (Error: {dashboard.data['codeChanges'].get('error')})")
        print(f"   Emails: {len(dashboard.data['emails']['emails'])} (Error: {dashboard.data['emails'].get('error')})")
        
    except Exception as e:
        print(f"   Exception during refresh: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_dashboard()