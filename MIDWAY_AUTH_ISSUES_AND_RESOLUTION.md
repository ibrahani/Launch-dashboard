# Midway Authentication Issues & Resolution Guide

## 🚨 Current Issues with Real Midway Authentication

### 1. **OAuth2 Client Registration Required**
**Issue**: The dashboard cannot authenticate with real Midway because it lacks a registered OAuth2 client.

**Current Status**: 
- Using placeholder client ID: `'launch-dashboard'`
- No actual client credentials from Amazon IT
- Authentication requests will fail with "invalid_client" error

**Impact**: 
- Cannot redirect to real Midway authentication
- Token exchange will fail
- Users cannot access real operational data

### 2. **Missing Client Credentials**
**Issue**: OAuth2 requires registered client credentials that we don't have.

**Required Credentials**:
- **Client ID**: Unique identifier for the dashboard application
- **Client Secret**: Secret key for secure token exchange (if required)
- **Redirect URIs**: Approved callback URLs for OAuth2 flow

### 3. **Endpoint Configuration**
**Issue**: Using placeholder Midway OAuth2 endpoints that may not be correct.

**Current Endpoints** (may be incorrect):
```
https://midway-auth.amazon.com/oauth2/authorize
https://midway-auth.amazon.com/oauth2/token  
https://midway-auth.amazon.com/oauth2/userinfo
```

## 🛠 Resolution Steps

### Step 1: Register OAuth2 Client with Amazon IT

#### **Who to Contact**:
- **Amazon IT Security Team**
- **Identity & Access Management (IAM) Team**
- **Internal Developer Tools Team**

#### **Information to Provide**:
1. **Application Name**: "Launch Dashboard"
2. **Application Description**: "Internal operational monitoring dashboard for launch activities"
3. **Application Type**: "Web Application"
4. **Redirect URIs**: 
   - `http://localhost:5005/auth/callback` (development)
   - `https://your-domain.amazon.com/auth/callback` (production)
5. **Scopes Requested**: 
   - `openid` (required for authentication)
   - `profile` (user profile information)
   - `email` (user email address)
6. **Grant Type**: "Authorization Code with PKCE"
7. **Business Justification**: "Operational monitoring and incident response dashboard"

#### **How to Submit Request**:
```bash
# Option 1: Create SIM-T ticket
# Category: IT Services > Identity & Access Management > OAuth2 Client Registration

# Option 2: Contact via internal channels
# Email: it-security@amazon.com (if available)
# Slack: #it-security or #developer-tools (if available)

# Option 3: Use internal request system
# Visit: https://internal-it.amazon.com/oauth2-registration (example URL)
```

### Step 2: Obtain Correct Midway Endpoints

#### **Research Required**:
1. **Find actual Midway OAuth2 endpoints**
   - Check internal documentation
   - Contact Midway team directly
   - Look for existing integrations as examples

2. **Verify endpoint URLs**:
   ```python
   # Current (placeholder) endpoints:
   'auth_url': 'https://midway-auth.amazon.com/oauth2/authorize'
   'token_url': 'https://midway-auth.amazon.com/oauth2/token'
   'userinfo_url': 'https://midway-auth.amazon.com/oauth2/userinfo'
   
   # May actually be something like:
   'auth_url': 'https://auth.midway.amazon.com/oauth2/v1/authorize'
   'token_url': 'https://auth.midway.amazon.com/oauth2/v1/token'
   'userinfo_url': 'https://auth.midway.amazon.com/oauth2/v1/userinfo'
   ```

#### **How to Find Correct Endpoints**:
```bash
# Check internal documentation
# Visit: https://w.amazon.com/bin/view/Midway/OAuth2Integration

# Search internal code repositories
# Look for: "midway oauth" or "midway-auth.amazon.com"

# Contact Midway team
# Email: midway-team@amazon.com (if available)
# Slack: #midway-support (if available)
```

### Step 3: Update Dashboard Configuration

Once you have the registered client credentials and correct endpoints:

#### **Update Configuration**:
```python
# In real_midway_auth_dashboard.py
self.midway_config = {
    'auth_url': 'https://ACTUAL_MIDWAY_AUTH_URL/oauth2/authorize',
    'token_url': 'https://ACTUAL_MIDWAY_AUTH_URL/oauth2/token', 
    'userinfo_url': 'https://ACTUAL_MIDWAY_AUTH_URL/oauth2/userinfo',
    'client_id': 'YOUR_REGISTERED_CLIENT_ID',
    'client_secret': 'YOUR_CLIENT_SECRET',  # If required
    'scopes': ['openid', 'profile', 'email']
}
```

#### **Environment Variables**:
```bash
# Create .env file
MIDWAY_CLIENT_ID=your_registered_client_id
MIDWAY_CLIENT_SECRET=your_client_secret  # If required
MIDWAY_AUTH_URL=https://actual_midway_auth_url
FLASK_SECRET_KEY=your_secure_secret_key
```

#### **Update Code**:
```python
# Load from environment
self.midway_config = {
    'auth_url': f"{os.getenv('MIDWAY_AUTH_URL')}/oauth2/authorize",
    'token_url': f"{os.getenv('MIDWAY_AUTH_URL')}/oauth2/token",
    'userinfo_url': f"{os.getenv('MIDWAY_AUTH_URL')}/oauth2/userinfo",
    'client_id': os.getenv('MIDWAY_CLIENT_ID'),
    'client_secret': os.getenv('MIDWAY_CLIENT_SECRET'),
    'scopes': ['openid', 'profile', 'email']
}
```

### Step 4: Test Real Authentication

#### **Testing Process**:
1. **Start dashboard** with real configuration
2. **Click "Sign in with Midway"**
3. **Verify redirect** to real Midway login page
4. **Complete authentication** with Amazon credentials
5. **Verify callback** and token exchange
6. **Check user info** retrieval
7. **Confirm dashboard** shows real data

#### **Test Script**:
```python
# Create test_real_midway_auth.py
def test_real_midway_auth():
    """Test real Midway authentication flow"""
    
    # Test 1: Check configuration
    assert os.getenv('MIDWAY_CLIENT_ID'), "Missing MIDWAY_CLIENT_ID"
    assert os.getenv('MIDWAY_AUTH_URL'), "Missing MIDWAY_AUTH_URL"
    
    # Test 2: Test auth URL generation
    dashboard = RealMidwayAuthDashboard()
    auth_url = dashboard.get_midway_auth_url('http://localhost:5005/auth/callback')
    assert 'midway' in auth_url.lower(), "Invalid auth URL"
    
    # Test 3: Test endpoint connectivity
    response = requests.get(os.getenv('MIDWAY_AUTH_URL'), timeout=10)
    assert response.status_code in [200, 302, 401], "Midway endpoint unreachable"
    
    print("✅ Real Midway authentication configuration valid")
```

## 🔍 Troubleshooting Common Issues

### Issue: "invalid_client" Error
**Cause**: Client ID not registered or incorrect
**Solution**: Verify client ID with Amazon IT registration

### Issue: "redirect_uri_mismatch" Error  
**Cause**: Callback URL not in approved redirect URIs
**Solution**: Add callback URL to registered redirect URIs

### Issue: "invalid_scope" Error
**Cause**: Requesting scopes not approved for client
**Solution**: Request only approved scopes or request additional scopes

### Issue: "access_denied" Error
**Cause**: User denied permission or insufficient privileges
**Solution**: Ensure user has proper Amazon credentials and permissions

## 📋 Quick Action Checklist

### Immediate Actions (You Can Do Now):
- [ ] **Create SIM-T ticket** for OAuth2 client registration
- [ ] **Research Midway endpoints** in internal documentation
- [ ] **Contact Midway team** for integration guidance
- [ ] **Prepare application details** for registration request

### After Registration (Once You Have Credentials):
- [ ] **Update configuration** with real client ID and endpoints
- [ ] **Set environment variables** for secure credential storage
- [ ] **Test authentication flow** with real Midway
- [ ] **Deploy to production** with HTTPS callback URLs

## 🎯 Expected Timeline

### **Registration Process**: 1-2 weeks
- Submit request: 1 day
- IT review and approval: 3-10 business days
- Receive credentials: 1-2 days

### **Implementation**: 1-2 days
- Update configuration: 2 hours
- Testing and debugging: 4-8 hours
- Production deployment: 2-4 hours

## 📞 Contact Information

### **For OAuth2 Registration**:
- **SIM-T Category**: IT Services > Identity & Access Management
- **Priority**: Normal (unless urgent business need)
- **Include**: All application details and business justification

### **For Midway Integration**:
- **Internal Wiki**: Search for "Midway OAuth2" or "Midway Integration"
- **Code Examples**: Look for existing Midway integrations in internal repos
- **Team Contacts**: Search phonetool for "Midway" team members

## 🚀 Current Workaround

While waiting for real Midway integration:

### **Use Simulated Authentication**:
- **URL**: http://localhost:5005
- **Method**: Click "Sign in with Midway" → Complete simulation
- **Result**: Full dashboard functionality with simulated auth

### **Use mwinit Integration**:
- **Method**: Run `mwinit` in terminal before starting dashboard
- **Result**: Dashboard detects existing Midway certificates
- **Limitation**: Requires terminal access and manual certificate refresh

---

**Summary**: The main issue is that real Midway authentication requires OAuth2 client registration with Amazon IT. Once registered and configured with correct endpoints, the existing code framework will work with minimal changes.