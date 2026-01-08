#!/usr/bin/env python3
"""
Authentication helper and dashboard tester
"""

import subprocess
import time
import requests

def check_mwinit_status():
    """Check current mwinit authentication status"""
    print("🔍 Checking current authentication status...")
    
    try:
        result = subprocess.run(['mwinit', '-l'], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✅ Authentication is valid!")
            print(f"   Output: {result.stdout.strip()}")
            return True
        else:
            print("❌ Authentication expired or not found")
            print(f"   Error: {result.stderr.strip()}")
            return False
    except subprocess.TimeoutExpired:
        print("⏰ Status check timed out")
        return False
    except Exception as e:
        print(f"❌ Error checking status: {e}")
        return False

def test_dashboard_with_auth():
    """Test if dashboard can access real data after authentication"""
    print("\n🧪 Testing dashboard data access...")
    
    try:
        # Test the dashboard API
        response = requests.get('http://localhost:5001/api/dashboard', timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            print("✅ Dashboard API is working!")
            
            # Check each data source
            for section in ['tickets', 'announcements', 'codeChanges']:
                section_data = data.get(section, {})
                error = section_data.get('error')
                note = section_data.get('note', '')
                
                if 'sample data' in note.lower():
                    print(f"   {section}: 📝 Still showing sample data (authentication may be needed)")
                elif error:
                    print(f"   {section}: ❌ {error[:50]}...")
                else:
                    print(f"   {section}: ✅ Working with real data!")
            
            return True
        else:
            print(f"❌ Dashboard API error: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Dashboard is not running. Start it with: python3 enhanced_app.py")
        return False
    except Exception as e:
        print(f"❌ Error testing dashboard: {e}")
        return False

def main():
    print("🔐 Amazon Authentication & Dashboard Tester")
    print("=" * 50)
    
    # Check current status
    is_authenticated = check_mwinit_status()
    
    if not is_authenticated:
        print("\n💡 To authenticate, run one of these commands:")
        print("   mwinit -f    (for FIDO2 security key with PIN)")
        print("   mwinit -o    (for OTP authentication)")
        print("   mwinit       (for standard U2F authentication)")
        print("\n📝 Steps:")
        print("   1. Run the mwinit command above")
        print("   2. Enter your security key PIN when prompted")
        print("   3. Touch your YubiKey when it blinks")
        print("   4. Run this script again to test")
    else:
        print("\n🎉 You're authenticated! Testing dashboard...")
        test_dashboard_with_auth()
    
    print(f"\n🌐 Dashboard URL: http://localhost:5001")
    print(f"📚 Setup Guide: http://localhost:5001/setup")

if __name__ == "__main__":
    main()