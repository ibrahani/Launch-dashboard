#!/usr/bin/env python3
"""
Inspect the actual MCP response structures to fix the parsing
"""

from proper_mcp_client import SimpleMCPClient
import json

def inspect_ticketing_response():
    """Inspect TicketingReadActions response structure"""
    print("🎫 Inspecting TicketingReadActions response...")
    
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
    print(f"Raw result: {json.dumps(result, indent=2)}")
    return result

def inspect_internal_search_response():
    """Inspect InternalSearch response structure"""
    print("\n🔍 Inspecting InternalSearch response...")
    
    client = SimpleMCPClient()
    
    params = {
        "domain": "BROADCAST",
        "query": "launch announcement",
        "pageSize": 5,
        "sortBy": "MODIFICATION_DATE",
        "sortOrder": "DESC"
    }
    
    result = client.call_tool_simple('InternalSearch', params)
    print(f"Raw result: {json.dumps(result, indent=2)}")
    return result

def inspect_code_search_response():
    """Inspect InternalCodeSearch response structure"""
    print("\n💻 Inspecting InternalCodeSearch response...")
    
    client = SimpleMCPClient()
    
    params = {
        "query": "launch OR release OR deploy",
        "searchType": "code"
    }
    
    result = client.call_tool_simple('InternalCodeSearch', params)
    print(f"Raw result: {json.dumps(result, indent=2)}")
    return result

if __name__ == "__main__":
    print("Inspecting MCP Response Structures")
    print("=" * 40)
    
    inspect_ticketing_response()
    inspect_internal_search_response()
    inspect_code_search_response()