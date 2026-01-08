# Launch Dashboard - Python Version

A lightweight Python-based dashboard that displays real-time data from Amazon internal systems using Builder MCP, plus Outlook.com email integration.

## Features

- **SEV-2 Tickets**: Real-time monitoring from SIM-T
- **Launch Announcements**: Internal broadcast announcements
- **Launch Emails**: Outlook.com emails related to launches
- **Code Changes**: Recent repository changes
- **Auto-refresh**: Updates every 5 minutes
- **Manual refresh**: Click refresh button for immediate updates

## Quick Start

1. **Install Python dependencies:**
   ```bash
   cd launch-dashboard-python
   pip3 install -r requirements.txt
   ```

2. **Configure Outlook integration (optional):**
   ```bash
   cp .env.example .env
   # Edit .env with your Azure app registration details
   ```

3. **Run the dashboard:**
   ```bash
   python3 app.py
   ```

4. **Open your browser:**
   ```
   http://localhost:5000
   ```

## Outlook Integration Setup

To integrate with Outlook.com emails:

### 1. Create Azure App Registration
1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to **Azure Active Directory** > **App registrations**
3. Click **New registration**
4. Name: "Launch Dashboard"
5. Redirect URI: `http://localhost:5000/auth/callback`
6. Click **Register**

### 2. Configure Permissions
1. Go to **API permissions**
2. Click **Add a permission**
3. Select **Microsoft Graph**
4. Choose **Delegated permissions**
5. Add: `Mail.Read`, `Mail.ReadBasic`, `User.Read`
6. Click **Grant admin consent**

### 3. Create Client Secret
1. Go to **Certificates & secrets**
2. Click **New client secret**
3. Copy the secret value

### 4. Update Environment Variables
Edit `.env` file with your values:
```bash
AZURE_CLIENT_ID=your_client_id_from_azure
AZURE_CLIENT_SECRET=your_client_secret_from_azure
AZURE_TENANT_ID=your_tenant_id_from_azure
```

### 5. Connect Outlook
1. Start the dashboard
2. Click **Connect Outlook** button
3. Sign in with your Microsoft account
4. Grant permissions

## How it Works

- **Backend**: Flask web server with Builder MCP integration
- **Frontend**: Bootstrap-based responsive dashboard with 4 panels
- **Data Sources**: Uses your existing Builder MCP installation + Outlook.com
- **Updates**: Background thread refreshes data every 5 minutes
- **Authentication**: OAuth2 flow for secure Outlook access

## API Endpoints

- `GET /` - Dashboard web interface
- `GET /api/dashboard` - All dashboard data (JSON)
- `GET /api/tickets` - SEV-2 tickets only
- `GET /api/announcements` - Launch announcements only
- `GET /api/emails` - Outlook emails only
- `GET /api/code-changes` - Code changes only
- `GET /api/refresh` - Manual data refresh
- `GET /auth/outlook` - Start Outlook authentication
- `GET /auth/callback` - OAuth callback handler

## Requirements

- Python 3.7+
- Builder MCP installed at `/Users/ibrahani/.toolbox/bin/builder-mcp`
- Amazon internal network access
- Microsoft account (for Outlook integration)

## Troubleshooting

**Builder MCP Issues:**
- Make sure Builder MCP is working: Test with other MCP tools first
- Check Python version: `python3 --version`
- Verify network access to Amazon internal systems

**Outlook Integration Issues:**
- Verify Azure app registration settings
- Check redirect URI matches exactly: `http://localhost:5000/auth/callback`
- Ensure all required permissions are granted
- Check `.env` file has correct values

The dashboard will show error messages if it can't connect to specific services and will work with partial data if some services are unavailable.