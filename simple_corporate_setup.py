#!/usr/bin/env python3
"""
Simplified Corporate Email Setup
Just shows you the steps without trying to automate everything
"""

def show_setup_instructions():
    print("📧 Corporate Email Integration Setup")
    print("=" * 50)
    
    print("\n🔧 Method 1: Device Code Flow (Recommended)")
    print("This method works without Azure Portal access:")
    print()
    print("1. Visit: https://aka.ms/devicelogin")
    print("2. Enter this code when prompted: (we'll generate one)")
    print("3. Sign in with your corporate account (ibrahani@amazon.co.uk)")
    print("4. Grant permission to read emails")
    print()
    print("⚠️  Note: This requires the dashboard to implement device code flow")
    print("    Currently not fully implemented in the dashboard.")
    
    print("\n🔧 Method 2: Manual Configuration")
    print("If your corporate account allows app passwords:")
    print()
    print("1. Go to: https://account.microsoft.com/security")
    print("2. Enable two-factor authentication")
    print("3. Create an app password")
    print("4. Update .env file with your credentials")
    print()
    print("⚠️  Note: Many corporate accounts disable app passwords")
    
    print("\n🔧 Method 3: Use Web Interface")
    print("For now, the easiest approach:")
    print()
    print("1. Visit: https://outlook.com")
    print("2. Sign in with your corporate account")
    print("3. Search for launch-related emails manually")
    print("4. The dashboard will show 'data unavailable' with a link")
    
    print("\n💡 Current Dashboard Status:")
    print("- SIM-T tickets: Will show 'unavailable' if Builder MCP fails")
    print("- Announcements: Will show 'unavailable' if internal search fails")
    print("- Code changes: Will show 'unavailable' if code search fails")
    print("- Emails: Will show 'unavailable' with link to outlook.com")
    
    print("\n🚀 To test the dashboard:")
    print("1. Run: python3 test_dashboard.py")
    print("2. Run: python3 app.py")
    print("3. Open: http://localhost:5000")

if __name__ == "__main__":
    show_setup_instructions()