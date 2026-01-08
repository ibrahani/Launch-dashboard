#!/usr/bin/env python3
"""
Test the MCP tools with correct names to verify they work
"""

from proper_mcp_client import SimpleMCPClient

def test_ticketing_tool():
    """Test the TicketingReadActions tool"""
    print("🎫 Testing TicketingReadActions...")
    
    client = SimpleMCPClient()
    
    params = {
        "action": "search-tickets",
        "input": {
            "currentSeverity": ["1", "2"],
            "status": ["Open", "Assigned", "Researching", "Work In Progress"],
            "responseFields": [
                "id", "title", "status", "extensions.tt.assignedGroup",
                "extensions.tt.impact", "createDate", "lastUpdatedDate", "description"
            ],
            "rows": 5,
            "sort": "lastUpdatedDate desc"
        }
    }
    
    result = client.call_tool_simple('TicketingReadActions', params)
    
    if 'error' in result:
        print(f"   ❌ Error: {result['error']}")
        return False
    else:
        print(f"   ✅ Success! Got response with keys: {list(result.keys())}")
        return True

def test_internal_search():
    """Test the InternalSearch tool"""
    print("\n🔍 Testing InternalSearch...")
    
    client = SimpleMCPClient()
    
    params = {
        "domain": "BROADCAST",
        "query": "launch announcement",
        "pageSize": 5,
        "sortBy": "MODIFICATION_DATE",
        "sortOrder": "DESC"
    }
    
    result = client.call_tool_simple('InternalSearch', params)
    
    if 'error' in result:
        print(f"   ❌ Error: {result['error']}")
        return False
    else:
        print(f"   ✅ Success! Got response with keys: {list(result.keys())}")
        return True

def test_code_search():
    """Test the InternalCodeSearch tool"""
    print("\n💻 Testing InternalCodeSearch...")
    
    client = SimpleMCPClient()
    
    params = {
        "query": "launch OR release OR deploy",
        "searchType": "code"
    }
    
    result = client.call_tool_simple('InternalCodeSearch', params)
    
    if 'error' in result:
        print(f"   ❌ Error: {result['error']}")
        return False
    else:
        print(f"   ✅ Success! Got response with keys: {list(result.keys())}")
        return True

if __name__ == "__main__":
    print("Testing MCP Tools with Correct Names")
    print("=" * 40)
    
    success_count = 0
    total_tests = 3
    
    if test_ticketing_tool():
        success_count += 1
    
    if test_internal_search():
        success_count += 1
    
    if test_code_search():
        success_count += 1
    
    print(f"\n📊 Results: {success_count}/{total_tests} tests passed")
    
    if success_count == total_tests:
        print("🎉 All MCP tools are working correctly!")
        print("The dashboard should now load data properly.")
    else:
        print("⚠️  Some MCP tools have issues.")
        print("The dashboard will show error messages for failed tools.")