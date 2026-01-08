#!/usr/bin/env python3
"""
Complete GitHub + Render.com Setup Guide
"""

import webbrowser
import subprocess
import time

def main():
    print("🚀 GitHub + Render.com Deployment Guide")
    print("=" * 50)
    
    print("\n📋 **STEP 1: Create GitHub Repository**")
    print("=" * 40)
    print("1. Opening GitHub for you...")
    
    try:
        webbrowser.open('https://github.com/new')
        print("✅ Browser opened to GitHub")
    except:
        print("❌ Could not open browser")
        print("   Please go to: https://github.com/new")
    
    print("\n2. On GitHub, create a new repository:")
    print("   - Repository name: launch-dashboard")
    print("   - Description: Launch Dashboard with Real Amazon Data")
    print("   - Public or Private: Your choice")
    print("   - ❌ DON'T initialize with README (we already have files)")
    print("   - Click 'Create repository'")
    
    print("\n3. After creating, GitHub will show you commands like:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/launch-dashboard.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    
    print("\n📤 **STEP 2: Push Your Code to GitHub**")
    print("=" * 45)
    
    username = input("\nEnter your GitHub username: ").strip()
    
    if username:
        repo_url = f"https://github.com/{username}/launch-dashboard.git"
        
        print(f"\n🔧 Setting up remote repository...")
        print(f"Repository URL: {repo_url}")
        
        # Set up git remote
        try:
            subprocess.run(['git', 'remote', 'add', 'origin', repo_url], 
                         capture_output=True, check=True)
            print("✅ Remote repository added")
        except subprocess.CalledProcessError:
            print("⚠️ Remote might already exist, updating...")
            subprocess.run(['git', 'remote', 'set-url', 'origin', repo_url], 
                         capture_output=True)
        
        # Push to GitHub
        print("\n🚀 Pushing code to GitHub...")
        try:
            subprocess.run(['git', 'branch', '-M', 'main'], check=True)
            result = subprocess.run(['git', 'push', '-u', 'origin', 'main'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Code pushed to GitHub successfully!")
                
                print(f"\n🌐 Your repository is now at:")
                print(f"   https://github.com/{username}/launch-dashboard")
                
                # Open the repository
                try:
                    webbrowser.open(f"https://github.com/{username}/launch-dashboard")
                    print("✅ Opening your GitHub repository...")
                except:
                    pass
                
            else:
                print("❌ Push failed. You might need to authenticate with GitHub.")
                print("Error:", result.stderr)
                print("\n🔐 GitHub Authentication Options:")
                print("1. Use GitHub CLI: gh auth login")
                print("2. Use personal access token")
                print("3. Use SSH key")
                
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n🎯 **STEP 3: Deploy on Render.com**")
    print("=" * 40)
    print("1. Opening Render.com for you...")
    
    try:
        webbrowser.open('https://render.com')
        print("✅ Browser opened to Render.com")
    except:
        print("❌ Could not open browser")
        print("   Please go to: https://render.com")
    
    print("\n2. On Render.com:")
    print("   - Click 'Get Started for Free'")
    print("   - Sign up with GitHub")
    print("   - Authorize Render to access your repositories")
    
    print("\n3. Create Web Service:")
    print("   - Click 'New +'")
    print("   - Select 'Web Service'")
    print("   - Connect your 'launch-dashboard' repository")
    
    print("\n4. Configure deployment:")
    print("   - Name: launch-dashboard")
    print("   - Environment: Python 3")
    print("   - Build Command: pip install -r requirements.txt")
    print("   - Start Command: gunicorn playwright_midway_dashboard:app --bind 0.0.0.0:$PORT")
    print("   - Instance Type: Free")
    print("   - Auto-Deploy: Yes")
    
    print("\n5. Click 'Create Web Service'")
    print("   - Deployment will take 5-10 minutes")
    print("   - You'll get a URL like: https://launch-dashboard-xyz.onrender.com")
    
    print("\n🎉 **Expected Result**")
    print("=" * 25)
    print("✅ Dashboard deployed worldwide")
    print("✅ Accessible from any device")
    print("✅ Auto-updates when you push to GitHub")
    print("✅ Free hosting (with some limitations)")
    
    print(f"\n📱 **Current Access (While Deploying)**")
    print(f"   Local: http://localhost:5006")
    print(f"   Network: http://10.16.10.127:5006")

if __name__ == '__main__':
    main()