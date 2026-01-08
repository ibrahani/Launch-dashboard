#!/usr/bin/env python3
"""
Test the authentication flow for the dashboard
"""

import requests
import json
import time

def test_dashboard_auth_flow():
    """Test the complete authentication flow"""
    
    base_url = "http://localhost:5003"
    
    print("🧪 Testing Dashboard Authentication Flow")
    print("=" * 50)
    
    # Test 1: Check initial auth status (should be unauthenticated)
    print("\n1. Testing initial authentication status...")
    try:
        response = requests.get(f"{base_url}/api/auth/status")
        auth_status = response.json()
        
        if not auth_status['authenticated']:
            print("✅ Initial status: Not authenticated (correct)")
        else:
            print("❌ Initial status: Already authenticated (unexpected)")
            
    except Exception as e:
        print(f"❌ Error checking auth status: {e}")
        return
    
    # Test 2: Check dashboard data (should show auth required)
    print("\n2. Testing dashboard data without authentication...")
    try:
        response = requests.get(f"{base_url}/api/dashboard")
        data = response.json()
        
        if data['tickets'].get('auth_required'):
            print("✅ Tickets panel: Shows auth required (correct)")
        else:
            print("❌ Tickets panel: Not showing auth required")
            
        if data['announcements'].get('auth_required'):
            print("✅ Announcements panel: Shows auth required (correct)")
        else:
            print("❌ Announcements panel: Not showing auth required")
            
    except Exception as e:
        print(f"❌ Error checking dashboard data: {e}")
        return
    
    # Test 3: Simulate authentication completion
    print("\n3. Testing authentication completion...")
    try:
        # Create a session to maintain cookies
        session = requests.Session()
        
        # Simulate the auth completion endpoint
        auth_data = {
            'success': True
        }
        
        response = session.post(f"{base_url}/auth/complete", json=auth_data)
        result = response.json()
        
        if result['success']:
            print("✅ Authentication completion: Success")
            
            # Wait a moment for data refresh
            time.sleep(2)
            
            # Test 4: Check auth status after authentication
            print("\n4. Testing authentication status after login...")
            response = session.get(f"{base_url}/api/auth/status")
            auth_status = response.json()
            
            if auth_status['authenticated']:
                print(f"✅ Post-auth status: Authenticated as {auth_status['username']}")
            else:
                print("❌ Post-auth status: Still not authenticated")
                
            # Test 5: Check dashboard data after authentication
            print("\n5. Testing dashboard data after authentication...")
            response = session.get(f"{base_url}/api/dashboard")
            data = response.json()
            
            if not data['tickets'].get('auth_required') and len(data['tickets']['tickets']) > 0:
                print(f"✅ Tickets panel: Shows {len(data['tickets']['tickets'])} real tickets")
            else:
                print("❌ Tickets panel: Still showing auth required or no data")
                
            if not data['announcements'].get('auth_required') and len(data['announcements']['announcements']) > 0:
                print(f"✅ Announcements panel: Shows {len(data['announcements']['announcements'])} real announcements")
            else:
                print("❌ Announcements panel: Still showing auth required or no data")
                
        else:
            print(f"❌ Authentication completion failed: {result}")
            
    except Exception as e:
        print(f"❌ Error during authentication test: {e}")
        return
    
    print("\n" + "=" * 50)
    print("🎉 Authentication Flow Test Complete!")
    print("\n💡 To test manually:")
    print("1. Visit http://localhost:5003")
    print("2. Click 'Sign in with Midway'")
    print("3. Complete the simulated authentication")
    print("4. Verify dashboard shows real data")

if __name__ == '__main__':
    test_dashboard_auth_flow()