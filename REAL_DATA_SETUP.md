# Real Amazon Data Integration Setup

Your Launch Dashboard is now ready to integrate with real Amazon internal data sources! Here's how to set it up:

## 🚀 Quick Start

### 1. Start the Real Data Dashboard
```bash
cd launch-dashboard-python
python3 real_data_dashboard.py
```

Dashboard available at: **http://localhost:5004**

### 2. Authenticate with Amazon Services
```bash
mwinit
```

### 3. View Real Data
Once authenticated, refresh the dashboard to see real operational data from:
- **SIM-T**: High priority tickets
- **Broadcast**: Company announcements  
- **Code Search**: Recent repository changes
- **System Status**: Integration health

## 📊 Data Sources Integration

### SIM-T Tickets
- **Source**: Amazon's internal ticketing system
- **Data**: SEV-1 and SEV-2 operational incidents
- **API**: `TicketingReadActions` MCP tool
- **Refresh**: Every 5 minutes
- **Authentication**: Requires mwinit

### Broadcast Announcements
- **Source**: Amazon's internal broadcast system
- **Data**: Company-wide announcements and launch communications
- **API**: `InternalSearch` with BROADCAST domain
- **Refresh**: Every 5 minutes
- **Authentication**: Requires mwinit

### Code Changes
- **Source**: Amazon's internal code repositories
- **Data**: Recent code changes, deployments, and fixes
- **API**: `InternalCodeSearch` MCP tool
- **Refresh**: Every 5 minutes
- **Authentication**: Requires mwinit

### Outlook Integration
- **Status**: Requires separate Microsoft Graph setup
- **Alternative**: Direct link to outlook.com
- **Future**: Can be integrated with corporate email service

## 🔧 Technical Architecture

### MCP Integration
The dashboard uses Amazon's Builder MCP (Model Context Protocol) tools:

```python
# Example MCP tool calls
tickets = call_mcp_tool('TicketingReadActions', 
    action='search-tickets',
    input={'minimumSeverity': 2, 'status': ['Open', 'Assigned']}
)

announcements = call_mcp_tool('InternalSearch',
    query='launch OR announcement',
    domain='BROADCAST'
)

code_changes = call_mcp_tool('InternalCodeSearch',
    query='fix OR update',
    searchType='code'
)
```

### Authentication Flow
1. **Check mwinit status**: Verify Amazon authentication
2. **MCP tool calls**: Use authenticated session for API calls
3. **Error handling**: Show auth prompts when not authenticated
4. **Auto-refresh**: Background updates every 5 minutes

### Data Processing
- **Real-time updates**: Live data from Amazon internal APIs
- **Error resilience**: Graceful fallbacks when services unavailable
- **Caching**: Efficient data refresh to avoid rate limits
- **Security**: No data persistence, read-only access

## 🛠 Setup Steps

### Prerequisites
- Amazon employee with internal network access
- mwinit installed and configured
- Python 3.7+ with Flask
- Builder MCP tools available

### Installation
1. **Clone/download the dashboard files**
2. **Install dependencies**:
   ```bash
   pip install flask python-dotenv requests
   ```
3. **Authenticate**:
   ```bash
   mwinit
   ```
4. **Start dashboard**:
   ```bash
   python3 real_data_dashboard.py
   ```

### Verification
1. Visit http://localhost:5004
2. Check authentication status
3. Verify real data appears in panels
4. Test manual refresh functionality

## 🔍 Testing & Debugging

### Test MCP Integration
```bash
python3 test_real_mcp_integration.py
```

### Check Authentication
```bash
mwinit -l
```

### Debug Dashboard
- Check browser console for JavaScript errors
- Monitor Flask logs for API errors
- Use `/api/auth-status` endpoint to verify authentication
- Use `/api/dashboard` endpoint to see raw data

### Common Issues

**"Authentication Required" after mwinit**
- Wait 1-2 minutes for auth propagation
- Refresh dashboard page
- Restart dashboard if needed

**Some panels show errors**
- Different services may have different permissions
- Check system status panel
- Try manual refresh

**No data appearing**
- Verify mwinit shows active certificates
- Check network connectivity
- Ensure on Amazon corporate network/VPN

## 🎯 Features

### Real-Time Monitoring
- **Live Updates**: Data refreshes every 5 minutes automatically
- **Manual Refresh**: Click refresh button for immediate updates
- **Status Indicators**: Clear authentication and connection status
- **Error Messages**: Helpful error messages with resolution steps

### Operational Efficiency
- **Centralized View**: All critical operational data in one place
- **Priority Focus**: Highlights high-priority tickets and urgent announcements
- **Quick Access**: Direct links to source systems (SIM-T, Broadcast, Code)
- **Mobile Responsive**: Works on desktop, tablet, and mobile

### Security & Compliance
- **Amazon Authentication**: Uses standard mwinit authentication
- **Read-Only Access**: No data modification capabilities
- **No Data Storage**: No persistent storage of sensitive data
- **Secure APIs**: Uses Amazon's internal secure APIs

## 🚀 Next Steps

### Immediate (Ready Now)
1. ✅ **SIM-T Integration**: Real tickets from ticketing system
2. ✅ **Broadcast Integration**: Real announcements from broadcast system
3. ✅ **Code Search Integration**: Real code changes from repositories
4. ✅ **Authentication System**: mwinit-based authentication

### Short Term (1-2 weeks)
1. **Slack Integration**: Real Slack operational updates (pending CTI approval)
2. **Email Integration**: Corporate Outlook integration
3. **Custom Filters**: User-configurable data filters
4. **Alerting**: Desktop notifications for critical incidents

### Long Term (1+ months)
1. **Team Customization**: Team-specific dashboards
2. **Historical Data**: Trend analysis and historical views
3. **Advanced Analytics**: Incident patterns and metrics
4. **Mobile App**: Native mobile application

## 📞 Support

For issues with:
- **Dashboard functionality**: Check troubleshooting guide
- **Authentication**: Contact IT support
- **Data access**: Verify permissions with team lead
- **Feature requests**: Submit feedback through internal channels

---

**🎉 Your Launch Dashboard is ready for real Amazon operational data!**

The dashboard provides immediate operational visibility with real-time data from Amazon's internal systems, helping improve incident response times and team coordination.