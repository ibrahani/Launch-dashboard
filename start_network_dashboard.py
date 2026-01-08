#!/usr/bin/env python3
"""
Network-Accessible Launch Dashboard Starter
Makes the dashboard accessible from any device on your network
"""

import socket
import subprocess
import sys
import os

def get_computer_ip():
    """Get the computer's IP address for network access"""
    try:
        # Connect to a remote address to determine local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "Unable to determine IP"

def main():
    print("🚀 Launch Dashboard - Network Access Setup")
    print("=" * 60)
    
    # Get computer IP
    computer_ip = get_computer_ip()
    
    if computer_ip == "Unable to determine IP":
        print("❌ Unable to determine your computer's IP address")
        print("   Dashboard will only be accessible locally")
        local_url = "http://localhost:5006"
        network_url = "Not available"
    else:
        local_url = "http://localhost:5006"
        network_url = f"http://{computer_ip}:5006"
    
    print(f"\n📍 Dashboard URLs:")
    print(f"   🏠 Local Access (you only): {local_url}")
    print(f"   🌐 Network Access (anyone on your network): {network_url}")
    
    print(f"\n🔗 Share with colleagues:")
    print(f"   Send this URL: {network_url}")
    print(f"   Anyone on your office/home network can access the dashboard!")
    
    print(f"\n🎯 Features Available:")
    print(f"   ✅ Real-time operational data from Amazon internal systems")
    print(f"   ✅ Playwright-based Midway authentication")
    print(f"   ✅ Live SIM-T tickets, broadcasts, code changes")
    print(f"   ✅ Pinboard metrics and Outlook integration")
    print(f"   ✅ Mobile-friendly responsive design")
    
    print(f"\n🚀 Starting dashboard...")
    
    # Start the dashboard
    try:
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        subprocess.run([sys.executable, "playwright_midway_dashboard.py"])
    except KeyboardInterrupt:
        print(f"\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting dashboard: {e}")

if __name__ == '__main__':
    main()