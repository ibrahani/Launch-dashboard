#!/usr/bin/env python3
"""
List all available MCP tools to fix the dashboard tool names
"""

import subprocess
import json

def list_mcp_tools():
    """List all available MCP tools"""
    mcp_path = '/Users/ibrahani/.toolbox/bin/builder-mcp'
    
    try:
        # Initialize and list tools
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "launch-dashboard", "version": "1.0.0"}
            }
        }
        
        list_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list"
        }
        
        process = subprocess.Popen(
            [mcp_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        requests = json.dumps(init_request) + '\n' + json.dumps(list_request) + '\n'
        stdout, stderr = process.communicate(requests, timeout=15)
        
        if process.returncode == 0:
            lines = [line.strip() for line in stdout.split('\n') if line.strip()]
            if len(lines) >= 2:
                tools_response = json.loads(lines[1])
                if 'result' in tools_response:
                    tools = tools_response['result'].get('tools', [])
                    
                    print(f"Found {len(tools)} MCP tools:")
                    print("=" * 50)
                    
                    # Group tools by category
                    ticketing_tools = []
                    search_tools = []
                    code_tools = []
                    other_tools = []
                    
                    for tool in tools:
                        name = tool.get('name', 'unknown')
                        description = tool.get('description', 'No description')[:100]
                        
                        if 'ticket' in name.lower() or 'sim' in name.lower():
                            ticketing_tools.append((name, description))
                        elif 'search' in name.lower() or 'internal' in name.lower():
                            search_tools.append((name, description))
                        elif 'code' in name.lower():
                            code_tools.append((name, description))
                        else:
                            other_tools.append((name, description))
                    
                    print("\n🎫 TICKETING TOOLS:")
                    for name, desc in ticketing_tools:
                        print(f"  - {name}")
                        print(f"    {desc}")
                    
                    print("\n🔍 SEARCH TOOLS:")
                    for name, desc in search_tools:
                        print(f"  - {name}")
                        print(f"    {desc}")
                    
                    print("\n💻 CODE TOOLS:")
                    for name, desc in code_tools:
                        print(f"  - {name}")
                        print(f"    {desc}")
                    
                    print("\n🔧 OTHER TOOLS:")
                    for name, desc in other_tools[:10]:  # Limit to first 10
                        print(f"  - {name}")
                        print(f"    {desc}")
                    
                    if len(other_tools) > 10:
                        print(f"  ... and {len(other_tools) - 10} more tools")
                    
                    return tools
                    
        print(f"Error: {stderr}")
        return []
        
    except Exception as e:
        print(f"Error listing tools: {e}")
        return []

if __name__ == "__main__":
    list_mcp_tools()