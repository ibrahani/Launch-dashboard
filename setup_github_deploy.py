#!/usr/bin/env python3
"""
GitHub Repository Setup for Easy Cloud Deployment
"""

import subprocess
import os
import sys

def run_command(command, description=""):
    """Run a command and show output"""
    print(f"🔧 {description}")
    print(f"Running: {command}")
    
    try:
        result = subprocess.run(command, shell=True, text=True)
        if result.returncode == 0:
            print("✅ Success!")
            return True
        else:
            print(f"❌ Failed with exit code {result.returncode}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("🚀 GitHub Repository Setup")
    print("=" * 40)
    
    # Check if we're in a git repository
    if not os.path.exists('.git'):
        print("❌ Not in a git repository. Please run from launch-dashboard-python directory.")
        return
    
    print("📋 Current repository status:")
    run_command("git status --porcelain", "Checking git status")
    
    print("\n📤 Setting up for cloud deployment...")
    
    # Add all files
    run_command("git add .", "Adding all files")
    
    # Commit changes
    run_command('git commit -m "Prepare for cloud deployment"', "Committing changes")
    
    print("\n🌐 **Next Steps for Cloud Deployment:**")
    print("=" * 50)
    
    print("\n🥇 **Option 1: Render.com (Recommended)**")
    print("1. Go to https://render.com")
    print("2. Sign up with GitHub")
    print("3. Click 'New Web Service'")
    print("4. Connect your GitHub repository")
    print("5. Use these exact settings:")
    print("   - Name: launch-dashboard")
    print("   - Environment: Python 3")
    print("   - Build Command: pip install -r requirements.txt")
    print("   - Start Command: gunicorn playwright_midway_dashboard:app --bind 0.0.0.0:$PORT")
    print("   - Auto-Deploy: Yes")
    print("6. Click 'Create Web Service'")
    print("7. Wait 5-10 minutes for deployment")
    print("8. Your dashboard will be live!")
    
    print("\n🥈 **Option 2: Vercel**")
    print("1. Go to https://vercel.com")
    print("2. Sign up with GitHub")
    print("3. Click 'New Project'")
    print("4. Import your repository")
    print("5. Deploy automatically")
    
    print("\n🥉 **Option 3: Railway**")
    print("1. Go to https://railway.app")
    print("2. Sign up with GitHub")
    print("3. Click 'New Project'")
    print("4. Deploy from GitHub repo")
    
    print("\n📱 **Option 4: Replit (Instant)**")
    print("1. Go to https://replit.com")
    print("2. Click 'Create Repl'")
    print("3. Import from GitHub")
    print("4. Run instantly")
    
    print("\n🔗 **GitHub Repository Info:**")
    print("If you need to create a GitHub repository:")
    print("1. Go to https://github.com/new")
    print("2. Create repository: 'launch-dashboard'")
    print("3. Run these commands:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/launch-dashboard.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    
    print("\n🎯 **Immediate Access (While Deploying):**")
    print(f"   Local: http://localhost:5006")
    print(f"   Network: http://10.16.10.127:5006")
    print("\nStart now: python3 playwright_midway_dashboard.py")

if __name__ == '__main__':
    main()