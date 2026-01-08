#!/bin/bash

echo "🚀 Quick Deploy to Heroku"
echo "========================="

# Check if logged in to Heroku
if ! heroku auth:whoami > /dev/null 2>&1; then
    echo "🔐 Please login to Heroku first:"
    echo "   heroku login"
    echo ""
    echo "Then run this script again."
    exit 1
fi

# Generate unique app name
APP_NAME="launch-dashboard-$(date +%s | tail -c 7)"

echo "📱 Creating Heroku app: $APP_NAME"

# Create Heroku app
if heroku create $APP_NAME; then
    echo "✅ App created successfully!"
    echo ""
    echo "🚀 Deploying dashboard..."
    
    # Deploy to Heroku
    if git push heroku main; then
        echo ""
        echo "🎉 DEPLOYMENT SUCCESSFUL!"
        echo "========================="
        echo ""
        echo "🌐 Your dashboard is live at:"
        echo "   https://$APP_NAME.herokuapp.com"
        echo ""
        echo "🔗 Opening dashboard in browser..."
        heroku open -a $APP_NAME
        
        echo ""
        echo "📋 Management commands:"
        echo "   View logs: heroku logs --tail -a $APP_NAME"
        echo "   Restart:   heroku restart -a $APP_NAME"
        echo "   Info:      heroku info -a $APP_NAME"
        
    else
        echo "❌ Deployment failed!"
        echo "Check logs: heroku logs --tail -a $APP_NAME"
    fi
else
    echo "❌ Failed to create Heroku app"
    echo "Try with a different name: heroku create your-unique-name"
fi