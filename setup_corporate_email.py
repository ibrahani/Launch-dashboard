#!/usr/bin/env python3
"""
Corporate Email Setup for Launch Dashboard
Uses device code flow - no Azure Portal access required!
"""

import os
import time
from corporate_email_service import CorporateEmailService

def setup_corporate_email():
    """Set up corporate email integration using device code flow"""
    print("🏢 Launch Dashboard - Corporate Email Setup")
    print("=" * 50)
    print("This setup uses Microsoft's device code flow.")
    print("✅ No Azure Portal access required!")
    print("✅ Works with any corporate Microsoft account!")
    print("✅ No app registration needed!")
    
    service = CorporateEmailService()
    
    print("\n🔐 Starting authentication...")
    device_code_data = service.start_device_code_flow()
    
    if not device_code_data:
        print("❌ Failed to start authentication flow")
        return False
    
    print(f"\n📱 Please follow these steps:")
    print(f"1. Go to: {device_code_data['verification_uri']}")
    print(f"2. Enter code: {device_code_data['user_code']}")
    print(f"3. Sign in with your corporate Microsoft account")
    print(f"4. Grant permission to read your emails")
    
    print(f"\n⏳ Waiting for you to complete authentication...")
    print(f"   (This will timeout in {device_code_data.get('expires_in', 900)} seconds)")
    
    # Poll for token
    token_data = service.poll_for_token(device_code_data)
    
    if token_data:
        print("\n✅ Authentication successful!")
        
        # Test the connection
        print("🔍 Testing email access...")
        result = service.search_launch_emails(days_back=1, max_results=5)
        
        if result.get('error'):
            print(f"⚠️  Email test failed: {result['error']}")
        else:
            print(f"✅ Found {result['total']} launch-related emails!")
            
        # Get user info
        user_info = service.get_user_info()
        if user_info:
            print(f"👤 Authenticated as: {user_info.get('displayName')} ({user_info.get('mail')})")
        
        print("\n🎉 Corporate email integration is ready!")
        print("The dashboard will now show your real corporate emails.")
        
        return True
    else:
        print("\n❌ Authentication failed or timed out")
        print("Please try again or check your network connection.")
        return False

def test_existing_auth():
    """Test if there's an existing authentication"""
    print("🔍 Testing existing authentication...")
    
    service = CorporateEmailService()
    # Note: In a real implementation, you'd load saved tokens from a file
    
    print("ℹ️  No persistent token storage implemented yet.")
    print("You'll need to re-authenticate each time you restart the dashboard.")
    print("This is normal for the current implementation.")
    
    return False

if __name__ == "__main__":
    print("Launch Dashboard - Corporate Email Setup")
    print("=" * 45)
    
    choice = input("Choose an option:\n1. Set up corporate email authentication\n2. Test existing authentication\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        success = setup_corporate_email()
        if success:
            print("\n🚀 Next steps:")
            print("1. Start the dashboard: python3 app.py")
            print("2. The email panel will show your corporate emails!")
            print("3. Re-run this script if authentication expires")
    elif choice == "2":
        test_existing_auth()
    else:
        print("Invalid choice. Please run the script again.")