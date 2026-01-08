#!/usr/bin/env python3
"""
Setup script for Slack integration in Launch Dashboard
"""

import os
from dotenv import load_dotenv, set_key

def setup_slack_integration():
    """Interactive setup for Slack integration"""
    
    print("🚀 Launch Dashboard - Slack Integration Setup")
    print("=" * 50)
    
    # Load existing environment variables
    load_dotenv()
    
    print("\nSlack integration allows the dashboard to show operational updates")
    print("from your Slack channels (incidents, deployments, alerts, etc.)")
    print()
    
    # Check if already configured
    existing_bot_token = os.getenv('SLACK_BOT_TOKEN')
    existing_user_token = os.getenv('SLACK_USER_TOKEN')
    
    if existing_bot_token or existing_user_token:
        print("✅ Slack tokens already configured!")
        print(f"Bot token: {'Set' if existing_bot_token else 'Not set'}")
        print(f"User token: {'Set' if existing_user_token else 'Not set'}")
        
        reconfigure = input("\nReconfigure Slack integration? (y/N): ").lower().strip()
        if reconfigure != 'y':
            print("Keeping existing configuration.")
            return
    
    print("\n📋 Slack Setup Instructions:")
    print("1. Go to https://api.slack.com/apps")
    print("2. Create a new app or select an existing one")
    print("3. Go to 'OAuth & Permissions'")
    print("4. Add these scopes:")
    print("   Bot Token Scopes:")
    print("   - channels:history")
    print("   - channels:read")
    print("   - groups:history")
    print("   - groups:read")
    print("   - im:history")
    print("   - mpim:history")
    print("   User Token Scopes (optional, for private channels):")
    print("   - channels:history")
    print("   - channels:read")
    print("5. Install the app to your workspace")
    print("6. Copy the tokens below")
    print()
    
    # Get bot token
    bot_token = input("Enter your Slack Bot User OAuth Token (xoxb-...): ").strip()
    if bot_token and not bot_token.startswith('xoxb-'):
        print("⚠️  Bot tokens should start with 'xoxb-'")
    
    # Get user token (optional)
    user_token = input("Enter your Slack User OAuth Token (xoxp-...) [optional]: ").strip()
    if user_token and not user_token.startswith('xoxp-'):
        print("⚠️  User tokens should start with 'xoxp-'")
    
    # Save to .env file
    env_file = '.env'
    
    if bot_token:
        set_key(env_file, 'SLACK_BOT_TOKEN', bot_token)
        print(f"✅ Bot token saved to {env_file}")
    
    if user_token:
        set_key(env_file, 'SLACK_USER_TOKEN', user_token)
        print(f"✅ User token saved to {env_file}")
    
    if not bot_token and not user_token:
        print("❌ No tokens provided. Slack integration will use sample data.")
        return
    
    print("\n🎉 Slack integration configured!")
    print("\nThe dashboard will now show operational updates from these channels:")
    print("- #incidents")
    print("- #deployments") 
    print("- #alerts")
    print("- #general")
    print("- #engineering")
    print("- #ops-updates")
    print("- #launch-updates")
    print("\nRestart the dashboard to apply changes.")

def test_slack_connection():
    """Test the Slack connection"""
    from slack_service import SlackService
    
    print("\n🔍 Testing Slack Connection...")
    
    slack = SlackService()
    
    if not slack.is_configured():
        print("❌ Slack not configured. Run setup first.")
        return
    
    # Test connection
    result = slack.test_connection()
    
    if result['success']:
        print("✅ Slack connection successful!")
        print(f"Team: {result.get('team', 'Unknown')}")
        print(f"User: {result.get('user', 'Unknown')}")
        
        # Test getting channels
        print("\n📋 Available channels:")
        channels = slack.get_channels()
        
        if channels:
            for channel in channels[:10]:  # Show first 10
                status = "✅" if channel['is_member'] else "❌"
                privacy = "🔒" if channel['is_private'] else "🌐"
                print(f"  {status} {privacy} #{channel['name']} ({channel['member_count']} members)")
            
            if len(channels) > 10:
                print(f"  ... and {len(channels) - 10} more channels")
        else:
            print("  No channels found")
        
        # Test getting sample updates
        print("\n📢 Testing operational updates...")
        updates = slack.get_operational_updates(hours_back=24)
        
        if updates['error']:
            print(f"❌ Error: {updates['error']}")
        else:
            print(f"✅ Found {updates['total']} operational updates")
            if updates['total'] > 0:
                print("Recent updates:")
                for update in updates['updates'][:3]:
                    print(f"  • #{update['channel_name']}: {update['text'][:60]}...")
    else:
        print(f"❌ Connection failed: {result['error']}")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        test_slack_connection()
    else:
        setup_slack_integration()
        
        # Ask if user wants to test
        test_now = input("\nTest Slack connection now? (Y/n): ").lower().strip()
        if test_now != 'n':
            test_slack_connection()