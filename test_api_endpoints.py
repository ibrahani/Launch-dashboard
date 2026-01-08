#!/usr/bin/env python3
"""
Test the Flask API endpoints to make sure they return proper JSON
"""

import requests
import json
import time
import subprocess
import signal
import os

def test_dashboard_api():
    """Test the dashboard API endpoints"""
    print("🚀 Testing Dashboard API Endpoints...")
    print("=" * 40)
    
    # Start the Flask app in background
    print("Starting Flask app...")
    process = subprocess.Popen(
        ['python3', 'app.py'],
        cwd='launch-dashboard-python',
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Wait for server to start
    time.sleep(3)
    
    try:
        base_url = 'http://localhost:5000'
        
        # Test main dashboard endpoint
        print("\n1. Testing /api/dashboard...")
        try:
            response = requests.get(f'{base_url}/api/dashboard', timeout=10)
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Status: {response.status_code}")
                print(f"   Keys: {list(data.keys())}")
                
                # Check each section
                for section in ['tickets', 'announcements', 'codeChanges', 'emails']:
                    section_data = data.get(section, {})
                    error = section_data.get('error')
                    unavailable = section_data.get('unavailable', False)
                    
                    if error:
                        print(f"   {section}: ❌ {error[:50]}...")
                    elif unavailable:
                        print(f"   {section}: ⚠️  Unavailable")
                    else:
                        print(f"   {section}: ✅ Working")
                        
            else:
                print(f"   ❌ Status: {response.status_code}")
                print(f"   Error: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {e}")
        
        # Test individual endpoints
        endpoints = ['/api/tickets', '/api/announcements', '/api/code-changes', '/api/emails']
        
        for endpoint in endpoints:
            print(f"\n2. Testing {endpoint}...")
            try:
                response = requests.get(f'{base_url}{endpoint}', timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    print(f"   ✅ Status: {response.status_code}")
                    print(f"   Keys: {list(data.keys())}")
                    if data.get('error'):
                        print(f"   Error: {data['error'][:50]}...")
                else:
                    print(f"   ❌ Status: {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"   ❌ Request failed: {e}")
        
        print(f"\n🌐 Dashboard should be available at: {base_url}")
        print("   Check the browser to see if error messages display properly")
        
    finally:
        # Clean up
        print("\nStopping Flask app...")
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()

if __name__ == "__main__":
    test_dashboard_api()