#!/usr/bin/env python3
"""
Explore MCP tools that could provide real operational data
"""

from proper_mcp_client import SimpleMCPClient
import json

def test_taskei_tools():
    """Test Taskei tools which might have better data access"""
    print("📋 Testing Taskei Tools (SIM replacement)...")
    
    client = SimpleMCPClient()
    
    # Test getting user's rooms first
    print("\n1. Testing TaskeiGetRooms...")
    try:
        result = client.call_tool_simple('TaskeiGetRooms', {})
        print(f"   Result: {json.dumps(result, indent=2)[:500]}...")
        
        if 'content' in result and isinstance(result['content'], list):
            content_text = result['content'][0].get('text', '{}')
            parsed = json.loads(content_text)
            if 'rooms' in parsed:
                print(f"   Found {len(parsed['rooms'])} rooms")
                return parsed['rooms'][:3]  # Return first 3 rooms for testing
    except Exception as e:
        print(f"   Error: {e}")
    
    return []

def test_taskei_tasks(rooms):
    """Test getting tasks from Taskei rooms"""
    print("\n2. Testing TaskeiListTasks...")
    
    client = SimpleMCPClient()
    
    for room in rooms:
        room_id = room.get('id')
        room_name = room.get('name', 'Unknown')
        
        print(f"\n   Testing room: {room_name} ({room_id})")
        
        params = {
            "roomId": room_id,
            "status": "Open",
            "priority": "High",
            "pagination": {"maxResults": 5}
        }
        
        try:
            result = client.call_tool_simple('TaskeiListTasks', params)
            if 'content' in result:
                content_text = result['content'][0].get('text', '{}')
                parsed = json.loads(content_text)
                tasks = parsed.get('tasks', [])
                print(f"     Found {len(tasks)} high priority tasks")
                
                if tasks:
                    return room_id, tasks[:3]  # Return room and sample tasks
        except Exception as e:
            print(f"     Error: {e}")
    
    return None, []

def test_internal_websites():
    """Test ReadInternalWebsites for direct data access"""
    print("\n📡 Testing ReadInternalWebsites...")
    
    client = SimpleMCPClient()
    
    # Test accessing SIM-T directly
    urls = [
        "https://t.corp.amazon.com/issues/?q=status:Open+AND+severity:1,2",
        "https://broadcast.amazon.com",
        "https://code.amazon.com"
    ]
    
    for url in urls:
        print(f"\n   Testing: {url}")
        try:
            result = client.call_tool_simple('ReadInternalWebsites', {"inputs": [url]})
            if 'content' in result:
                content_text = result['content'][0].get('text', '')
                if len(content_text) > 100:
                    print(f"     ✅ Got {len(content_text)} characters of data")
                    return True
                else:
                    print(f"     ⚠️  Limited data: {content_text[:100]}")
        except Exception as e:
            print(f"     ❌ Error: {e}")
    
    return False

def test_alternative_search():
    """Test alternative search approaches"""
    print("\n🔍 Testing Alternative Search Approaches...")
    
    client = SimpleMCPClient()
    
    # Try different domains and queries
    test_cases = [
        {"domain": "ALL", "query": "SEV-1 OR SEV-2", "pageSize": 5},
        {"domain": "WIKI", "query": "launch process", "pageSize": 5},
        {"domain": "POLICY", "query": "incident response", "pageSize": 5}
    ]
    
    for params in test_cases:
        print(f"\n   Testing: {params}")
        try:
            result = client.call_tool_simple('InternalSearch', params)
            if 'content' in result:
                content_text = result['content'][0].get('text', '{}')
                parsed = json.loads(content_text)
                content_data = parsed.get('content', {})
                results = content_data.get('results', [])
                print(f"     Found {len(results)} results")
                
                if results:
                    print(f"     Sample: {results[0].get('displayTitle', 'No title')[:50]}")
        except Exception as e:
            print(f"     Error: {e}")

if __name__ == "__main__":
    print("🔍 Exploring Operational Data Sources")
    print("=" * 50)
    
    # Test Taskei (modern SIM replacement)
    rooms = test_taskei_tools()
    if rooms:
        room_id, tasks = test_taskei_tasks(rooms)
        if tasks:
            print(f"\n✅ Found operational data in Taskei!")
            print(f"   Room: {room_id}")
            print(f"   Tasks: {len(tasks)}")
    
    # Test direct website access
    if test_internal_websites():
        print(f"\n✅ Direct website access works!")
    
    # Test alternative searches
    test_alternative_search()
    
    print(f"\n💡 Recommendations:")
    print("1. Use Taskei tools for task/issue data (modern SIM)")
    print("2. Use ReadInternalWebsites for direct data scraping")
    print("3. Try different InternalSearch domains")
    print("4. Consider authentication with mwinit/midway")