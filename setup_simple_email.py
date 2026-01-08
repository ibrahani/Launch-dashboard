#!/usr/bin/env python3
"""
Simple Email Setup for Launch Dashboard
No Azure Portal access required - uses IMAP directly
"""

import os
import webbrowser
import secrets

def create_env_file():
    """Create .env file with simple email configuration"""
    print("📧 Launch Dashboard - Simple Email Setup")
    print("=" * 50)
    print("This setup uses IMAP to connect directly to Outlook.com")
    print("No Azure Portal access required!")
    
    if os.path.exists('.env'):
        print("⚠️  .env file already exists!")
        overwrite = input("Do you want to overwrite it? (y/N): ").lower().strip()
        if overwrite != 'y':
            print("Setup cancelled.")
            return
    
    print("\n🔐 You'll need to create an App Password for your Microsoft account.")
    print("Opening Microsoft Account Security page...")
    
    # Open Microsoft account security page
    security_url = "https://account.microsoft.com/security"
    webbrowser.open(security_url)
    
    print("\n📝 Follow these steps:")
    print("1. Sign in to your Microsoft account")
    print("2. Go to 'Security' tab")
    print("3. Enable 'Two-step verification' if not already enabled")
    print("4. Click 'App passwords'")
    print("5. Click 'Create a new app password'")
    print("6. Name it 'Launch Dashboard'")
    print("7. Copy the generated password (it looks like: abcd-efgh-ijkl-mnop)")
    
    print("\n" + "=" * 50)
    
    # Get email configuration from user
    email_address = input("Enter your Outlook.com email address: ").strip()
    if not email_address:
        print("❌ Email address is required!")
        return
    
    if not any(domain in email_address.lower() for domain in ['outlook.com', 'hotmail.com', 'live.com']):
        print("⚠️  This setup is designed for Outlook.com, Hotmail.com, or Live.com accounts.")
        proceed = input("Continue anyway? (y/N): ").lower().strip()
        if proceed != 'y':
            return
    
    app_password = input("Enter your App Password (from Microsoft account): ").strip()
    if not app_password:
        print("❌ App Password is required!")
        return
    
    # Generate a random secret key
    flask_secret = secrets.token_hex(32)
    
    # Create .env file
    env_content = f"""# Flask Configuration
FLASK_SECRET_KEY={flask_secret}

# Simple Email Integration (No Azure required!)
OUTLOOK_EMAIL={email_address}
OUTLOOK_PASSWORD={app_password}

# Dashboard Configuration
REFRESH_INTERVAL_MINUTES=5
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("\n✅ .env file created successfully!")
    print("\n🔧 Next steps:")
    print("1. Run: python3 app.py")
    print("2. Open: http://localhost:5000")
    print("3. The dashboard will automatically search your emails!")
    
    print("\n📧 Email search includes:")
    print("   • launch announcement")
    print("   • product launch")
    print("   • feature launch")
    print("   • service launch")
    print("   • release announcement")
    print("   • go live")
    print("   • deployment")
    
    print("\n🔒 Security Notes:")
    print("   • Your app password is stored locally only")
    print("   • Uses secure IMAP connection")
    print("   • No data sent to third parties")

def test_configuration():
    """Test if the current email configuration works"""
    from dotenv import load_dotenv
    load_dotenv()
    
    email_address = os.getenv('OUTLOOK_EMAIL')
    app_password = os.getenv('OUTLOOK_PASSWORD')
    
    if not email_address or not app_password:
        print("❌ Email configuration not found in .env file")
        print("Run this script to set up email integration.")
        return False
    
    print("✅ Email configuration found!")
    print(f"Email: {email_address}")
    print("App Password: ****")
    
    # Test connection
    print("\n🔍 Testing connection...")
    try:
        from simple_email_service import SimpleEmailService
        service = SimpleEmailService()
        mail = service.connect()
        if mail:
            mail.logout()
            print("✅ Connection successful!")
            return True
        else:
            print("❌ Connection failed. Check your email and app password.")
            return False
    except Exception as e:
        print(f"❌ Connection test failed: {e}")
        return False

if __name__ == "__main__":
    print("Launch Dashboard - Simple Email Setup")
    print("=" * 45)
    
    choice = input("Choose an option:\n1. Set up new email configuration\n2. Test existing configuration\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        create_env_file()
    elif choice == "2":
        test_configuration()
    else:
        print("Invalid choice. Please run the script again.")