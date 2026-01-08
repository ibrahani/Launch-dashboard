#!/usr/bin/env python3
"""
Test script for Slack integration
"""

import os
import sys
from dotenv import load_dotenv

# Add current directory to path to import slack_service
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from slack_service import SlackService

def test_slack_integration():
    """Test the Slack integration functionality"""
    
    print("🧪 Testing Slack Integration")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    
    # Create Slack service
    slack = SlackService()
    
    # Test 1: Configuration check
    print("\n1. Configuration Check:")
    if slack.is_configured():
        print("✅ Slack tokens found")
        bot_token = os.getenv('SLACK_BOT_TOKEN')
        user_token = os.getenv('SLACK_USER_TOKEN')
        print(f"   Bot token: {'Set' if bot_token else 'Not set'}")
        print(f"   User token: {'Set' if user_token else 'Not set'}")
    else:
        print("❌ No Slack tokens configured")
        print("   Run 'python setup_slack.py' to configure")
    
    # Test 2: Connection test
    print("\n2. Connection Test:")
    connection = slack.test_connection()
    if connection['success']:
        print("✅ Connection successful")
        print(f"   Team: {connection.get('team', 'Unknown')}")
        print(f"   User: {connection.get('user', 'Unknown')}")
    else:
        print(f"❌ Connection failed: {connection['error']}")
    
    # Test 3: Get channels
    print("\n3. Channel Discovery:")
    channels = slack.get_channels()
    if channels:
        print(f"✅ Found {len(channels)} channels")
        
        # Show monitored channels
        monitored = [ch for ch in channels if ch['name'] in slack.monitored_channels]
        if monitored:
            print(f"   Monitored channels ({len(monitored)}):")
            for ch in monitored:
                member_status = "✅" if ch['is_member'] else "❌"
                print(f"     {member_status} #{ch['name']} ({ch['member_count']} members)")
        else:
            print("   No monitored channels found")
            print("   Available channels:")
            for ch in channels[:5]:
                print(f"     #{ch['name']}")
    else:
        print("❌ No channels found")
    
    # Test 4: Get operational updates
    print("\n4. Operational Updates:")
    updates = slack.get_operational_updates(hours_back=24)
    
    if updates['error']:
        print(f"❌ Error getting updates: {updates['error']}")
    else:
        print(f"✅ Found {updates['total']} operational updates")
        
        if updates.get('source') == 'sample_data':
            print("   📝 Using sample data (Slack not configured)")
        else:
            print(f"   📊 From {len(updates.get('channels_monitored', []))} channels")
        
        # Show sample updates
        if updates['updates']:
            print("   Recent updates:")
            for update in updates['updates'][:3]:
                urgency_emoji = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(update['urgency'], "⚪")
                print(f"     {urgency_emoji} #{update['channel_name']}: {update['text'][:50]}...")
    
    # Test 5: Sample data test
    print("\n5. Sample Data Test:")
    sample = slack.get_sample_updates()
    print(f"✅ Sample data contains {sample['total']} updates")
    
    print("\n" + "=" * 40)
    print("🎉 Slack integration test complete!")
    
    if not slack.is_configured():
        print("\n💡 To enable real Slack data:")
        print("   1. Run: python setup_slack.py")
        print("   2. Configure your Slack tokens")
        print("   3. Restart the dashboard")

if __name__ == '__main__':
    test_slack_integration()