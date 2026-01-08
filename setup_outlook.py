#!/usr/bin/env python3
"""
Setup script for Outlook integration
Helps configure Azure app registration for the Launch Dashboard
"""

import os
import webbrowser
from urllib.parse import quote

def create_env_file():
    """Create .env file with Azure configuration"""
    print("🚀 Launch Dashboard - Outlook Setup")
    print("=" * 50)
    
    if os.path.exists('.env'):
        print("⚠️  .env file already exists!")
        overwrite = input("Do you want to overwrite it? (y/N): ").lower().strip()
        if overwrite != 'y':
            print("Setup cancelled.")
            return
    
    print("\n📋 You'll need to create an Azure App Registration first.")
    print("Opening Azure Portal in your browser...")
    
    # Open Azure portal
    azure_url = "https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade"
    webbrowser.open(azure_url)
    
    print("\n📝 Follow these steps in Azure Portal:")
    print("1. Click 'New registration'")
    print("2. Name: 'Launch Dashboard'")
    print("3. Supported account types: 'Accounts in any organizational directory and personal Microsoft accounts'")
    print("4. Redirect URI: Web -> http://localhost:5000/auth/callback")
    print("5. Click 'Register'")
    print("6. Copy the 'Application (client) ID'")
    print("7. Go to 'Certificates & secrets' -> 'New client secret' -> Copy the secret value")
    
    print("\n" + "=" * 50)
    
    # Get Azure configuration from user
    client_id = input("Enter your Azure Client ID: ").strip()
    if not client_id:
        print("❌ Client ID is required!")
        return
    
    client_secret = input("Enter your Azure Client Secret: ").strip()
    if not client_secret:
        print("❌ Client Secret is required!")
        return
    
    # Generate a random secret key
    import secrets
    flask_secret = secrets.token_hex(32)
    
    # Create .env file
    env_content = f"""# Flask Configuration
FLASK_SECRET_KEY={flask_secret}

# Microsoft Azure App Registration (for Outlook integration)
AZURE_CLIENT_ID={client_id}
AZURE_CLIENT_SECRET={client_secret}
AZURE_TENANT_ID=common
AZURE_REDIRECT_URI=http://localhost:5000/auth/callback

# Dashboard Configuration
REFRESH_INTERVAL_MINUTES=5
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("\n✅ .env file created successfully!")
    print("\n🔧 Next steps:")
    print("1. Run: python3 app.py")
    print("2. Open: http://localhost:5000")
    print("3. Click 'Connect Outlook' to authenticate")
    
    print("\n📧 The dashboard will search for emails containing:")
    print("   • launch announcement")
    print("   • product launch")
    print("   • feature launch")
    print("   • service launch")
    print("   • release announcement")
    print("   • go live")
    print("   • deployment notification")

def test_configuration():
    """Test if the current configuration works"""
    from dotenv import load_dotenv
    load_dotenv()
    
    client_id = os.getenv('AZURE_CLIENT_ID')
    client_secret = os.getenv('AZURE_CLIENT_SECRET')
    
    if not client_id or not client_secret:
        print("❌ Azure configuration not found in .env file")
        print("Run this script to set up Outlook integration.")
        return False
    
    print("✅ Azure configuration found!")
    print(f"Client ID: {client_id[:8]}...")
    print("Ready to connect to Outlook!")
    return True

if __name__ == "__main__":
    print("Launch Dashboard - Outlook Setup")
    print("=" * 40)
    
    choice = input("Choose an option:\n1. Set up new configuration\n2. Test existing configuration\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        create_env_file()
    elif choice == "2":
        test_configuration()
    else:
        print("Invalid choice. Please run the script again.")