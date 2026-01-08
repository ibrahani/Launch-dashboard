# Slack Integration for Launch Dashboard

The Launch Dashboard can integrate with Slack to show operational updates from your team's channels.

## Features

- **Operational Updates**: Automatically filters messages for operational relevance (incidents, deployments, alerts)
- **Multi-Channel Monitoring**: Monitors multiple channels simultaneously
- **Urgency Detection**: Categorizes updates by urgency (high, medium, low)
- **Real-time Updates**: Refreshes every 2 minutes
- **Fallback to Sample Data**: Shows sample data when not configured

## Quick Setup

1. **Run the setup script:**
   ```bash
   cd launch-dashboard-python
   python setup_slack.py
   ```

2. **Follow the interactive prompts** to configure your Slack tokens

3. **Restart the dashboard** to apply changes

## Manual Setup

### 1. Create a Slack App

1. Go to https://api.slack.com/apps
2. Click "Create New App" → "From scratch"
3. Name your app (e.g., "Launch Dashboard")
4. Select your workspace

### 2. Configure Permissions

Go to "OAuth & Permissions" and add these scopes:

**Bot Token Scopes:**
- `channels:history` - Read messages from public channels
- `channels:read` - View basic information about public channels
- `groups:history` - Read messages from private channels (if bot is added)
- `groups:read` - View basic information about private channels

**User Token Scopes (optional, for private channels):**
- `channels:history` - Read messages from channels
- `channels:read` - View basic information about channels

### 3. Install to Workspace

1. Click "Install to Workspace"
2. Authorize the app
3. Copy the tokens:
   - **Bot User OAuth Token** (starts with `xoxb-`)
   - **User OAuth Token** (starts with `xoxp-`, optional)

### 4. Configure Environment Variables

Create or update your `.env` file:

```bash
# Slack Integration
SLACK_BOT_TOKEN=xoxb-your-bot-token-here
SLACK_USER_TOKEN=xoxp-your-user-token-here  # Optional
```

## Monitored Channels

The dashboard automatically monitors channels with these names:
- `incidents`
- `deployments`
- `alerts`
- `general`
- `engineering`
- `ops-updates`
- `launch-updates`

Plus any channels containing keywords: `incident`, `alert`, `ops`, `deploy`

## Operational Keywords

Messages are filtered for operational relevance using these keywords:
- **Incidents**: incident, outage, down, error, alert, critical
- **Deployments**: deploy, deployment, release, launch, rollback
- **Severity**: sev-1, sev-2, sev1, sev2, p0, p1
- **Maintenance**: maintenance, scheduled, emergency

## Urgency Levels

- **High**: SEV-1, P0, critical, urgent, emergency, outage, down
- **Medium**: SEV-2, P1, alert, incident, deploy, maintenance
- **Low**: Everything else

## Testing

Test your Slack integration:

```bash
python setup_slack.py test
```

This will:
- Verify your tokens work
- List available channels
- Show sample operational updates

## Troubleshooting

### "Slack not configured" error
- Check your `.env` file has `SLACK_BOT_TOKEN` or `SLACK_USER_TOKEN`
- Restart the dashboard after adding tokens

### "Connection failed" error
- Verify your token is correct
- Check the token hasn't expired
- Ensure the app is installed in your workspace

### "No channels found"
- Add the bot to channels you want to monitor
- For private channels, use a User Token or add the bot as a member

### Rate limiting
- The dashboard limits requests to avoid Slack rate limits
- Only monitors up to 5 channels simultaneously
- Fetches maximum 50 messages per channel

## Security Notes

- **Bot tokens** can only access public channels where the bot is added
- **User tokens** can access private channels but require user permissions
- Tokens are stored in `.env` file - keep this file secure
- The dashboard only reads messages, never posts or modifies anything

## Sample Data

When Slack is not configured, the dashboard shows sample operational updates to demonstrate the feature. Configure real Slack integration to see your team's actual operational data.