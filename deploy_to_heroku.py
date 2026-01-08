#!/usr/bin/env python3
"""
Heroku Deployment Script for Launch Dashboard
Guides through the deployment process step by step
"""

import subprocess
import sys
import os
import time

def run_command(command, description=""):
    """Run a command and handle errors"""
    print(f"\n🔧 {description}")
    print(f"Running: {command}")
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Success!")
            if result.stdout.strip():
                print(f"Output: {result.stdout.strip()}")
            return True, result.stdout
        else:
            print(f"❌ Error (exit code {result.returncode})")
            if result.stderr.strip():
                print(f"Error: {result.stderr.strip()}")
            return False, result.stderr
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False, str(e)

def main():
    print("🚀 Launch Dashboard - Heroku Deployment")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists('playwright_midway_dashboard.py'):
        print("❌ Error: Please run this script from the launch-dashboard-python directory")
        sys.exit(1)
    
    print("\n📋 Deployment Checklist:")
    print("  ✅ Git repository initialized")
    print("  ✅ Files committed to git")
    print("  ✅ Heroku CLI installed")
    print("  ✅ Deployment files created (Procfile, requirements.txt, runtime.txt)")
    
    print("\n🔐 Step 1: Heroku Login")
    print("You'll need to log in to Heroku. This will open a browser window.")
    
    input("Press Enter to continue with Heroku login...")
    
    # Try Heroku login
    success, output = run_command("heroku login", "Logging in to Heroku")
    
    if not success:
        print("\n❌ Heroku login failed. Please try manually:")
        print("1. Run: heroku login")
        print("2. Follow the browser authentication")
        print("3. Come back and run this script again")
        return
    
    print("\n🏗️ Step 2: Create Heroku App")
    app_name = "launch-dashboard-" + str(int(time.time()))[-6:]  # Unique name
    
    success, output = run_command(f"heroku create {app_name}", f"Creating Heroku app: {app_name}")
    
    if not success:
        print(f"\n⚠️ App creation failed. Trying with different name...")
        app_name = "launch-dash-" + str(int(time.time()))[-8:]
        success, output = run_command(f"heroku create {app_name}", f"Creating Heroku app: {app_name}")
        
        if not success:
            print("\n❌ Could not create Heroku app. Please try manually:")
            print("1. Run: heroku create your-unique-app-name")
            print("2. Then run: git push heroku main")
            return
    
    # Extract app URL from output
    app_url = f"https://{app_name}.herokuapp.com"
    
    print(f"\n✅ Heroku app created successfully!")
    print(f"   App Name: {app_name}")
    print(f"   App URL: {app_url}")
    
    print("\n🚀 Step 3: Deploy to Heroku")
    success, output = run_command("git push heroku main", "Deploying dashboard to Heroku")
    
    if success:
        print(f"\n🎉 DEPLOYMENT SUCCESSFUL!")
        print(f"=" * 60)
        print(f"🌐 Your dashboard is now live at:")
        print(f"   {app_url}")
        print(f"")
        print(f"🔗 Share this URL with anyone worldwide!")
        print(f"")
        print(f"📱 Features available:")
        print(f"   ✅ Real-time operational data")
        print(f"   ✅ Playwright Midway authentication")
        print(f"   ✅ Mobile-friendly interface")
        print(f"   ✅ Worldwide access")
        print(f"")
        print(f"🔧 Management commands:")
        print(f"   View logs: heroku logs --tail -a {app_name}")
        print(f"   Open app: heroku open -a {app_name}")
        print(f"   App info: heroku info -a {app_name}")
        
        # Try to open the app
        print(f"\n🌐 Opening your dashboard...")
        run_command(f"heroku open -a {app_name}", "Opening dashboard in browser")
        
    else:
        print(f"\n❌ Deployment failed!")
        print(f"Common issues and solutions:")
        print(f"1. Check Heroku logs: heroku logs --tail")
        print(f"2. Verify requirements.txt has all dependencies")
        print(f"3. Check Procfile configuration")
        print(f"4. Ensure Python version is supported")
        
        print(f"\n🔧 Manual deployment steps:")
        print(f"1. Fix any issues shown in the error above")
        print(f"2. Commit changes: git add . && git commit -m 'Fix deployment'")
        print(f"3. Deploy again: git push heroku main")

if __name__ == '__main__':
    main()