"""
Proper MCP Client for Launch Dashboard
Follows the Model Context Protocol specification correctly
"""

import subprocess
import json
import time
import os
from typing import Dict, Any, Optional

class ProperMCPClient:
    def __init__(self, mcp_path: str = '/Users/ibrahani/.toolbox/bin/builder-mcp'):
        self.mcp_path = mcp_path
        self.process = None
        self.initialized = False
        self.request_id = 1
        
    def start_session(self) -> bool:
        """Start an MCP session"""
        try:
            if not os.path.exists(self.mcp_path):
                print(f"MCP not found at {self.mcp_path}")
                return False
                
            self.process = subprocess.Popen(
                [self.mcp_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=0  # Unbuffered
            )
            
            # Initialize the MCP session
            init_request = {
                "jsonrpc": "2.0",
                "id": self.request_id,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {
                        "roots": {
                            "listChanged": False
                        }
                    },
                    "clientInfo": {
                        "name": "launch-dashboard",
                        "version": "1.0.0"
                    }
                }
            }
            
            response = self._send_request(init_request, timeout=10)
            if response and not response.get('error'):
                self.initialized = True
                print("MCP session initialized successfully")
                return True
            else:
                print(f"MCP initialization failed: {response}")
                return False
                
        except Exception as e:
            print(f"Error starting MCP session: {e}")
            return False
    
    def _send_request(self, request: Dict[str, Any], timeout: int = 30) -> Optional[Dict[str, Any]]:
        """Send a request to MCP and get response"""
        if not self.process:
            return None
            
        try:
            # Send request
            request_str = json.dumps(request) + '\n'
            self.process.stdin.write(request_str)
            self.process.stdin.flush()
            
            # Read response with timeout
            import select
            ready, _, _ = select.select([self.process.stdout], [], [], timeout)
            
            if ready:
                response_str = self.process.stdout.readline()
                if response_str:
                    return json.loads(response_str.strip())
            
            return {"error": "Request timed out"}
            
        except Exception as e:
            return {"error": f"Request failed: {e}"}
    
    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Call an MCP tool"""
        if not self.initialized:
            if not self.start_session():
                return {"error": "Failed to initialize MCP session"}
        
        self.request_id += 1
        request = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": "tools/call",
            "params": {
                "name": tool_name,
                "arguments": arguments
            }
        }
        
        response = self._send_request(request, timeout=30)
        
        if response:
            if 'result' in response:
                return response['result']
            elif 'error' in response:
                return {"error": f"MCP tool error: {response['error']}"}
        
        return {"error": "No response from MCP"}
    
    def list_tools(self) -> Dict[str, Any]:
        """List available MCP tools"""
        if not self.initialized:
            if not self.start_session():
                return {"error": "Failed to initialize MCP session"}
        
        self.request_id += 1
        request = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": "tools/list"
        }
        
        response = self._send_request(request, timeout=15)
        
        if response and 'result' in response:
            return response['result']
        
        return {"error": "Failed to list tools"}
    
    def close_session(self):
        """Close the MCP session"""
        if self.process:
            try:
                self.process.terminate()
                self.process.wait(timeout=5)
            except:
                self.process.kill()
            finally:
                self.process = None
                self.initialized = False

# Simplified client that handles connection issues gracefully
class SimpleMCPClient:
    def __init__(self):
        self.mcp_path = '/Users/ibrahani/.toolbox/bin/builder-mcp'
        
    def call_tool_simple(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Simple tool call with proper error handling"""
        
        # Check if MCP exists
        if not os.path.exists(self.mcp_path):
            return {"error": f"Builder MCP not found at {self.mcp_path}"}
        
        try:
            # Use a simple approach - start process, send request, get response
            process = subprocess.Popen(
                [self.mcp_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            # Send initialize request first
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
            
            # Send tool call request
            tool_request = {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/call",
                "params": {
                    "name": tool_name,
                    "arguments": arguments
                }
            }
            
            # Combine requests
            requests = json.dumps(init_request) + '\n' + json.dumps(tool_request) + '\n'
            
            try:
                stdout, stderr = process.communicate(requests, timeout=30)
                
                if process.returncode != 0:
                    print(f"MCP process error for {tool_name}: {stderr}")
                    return {"error": f"MCP process failed: {stderr}"}
                
                # Parse responses (should be two JSON objects)
                lines = [line.strip() for line in stdout.split('\n') if line.strip()]
                
                if len(lines) >= 2:
                    try:
                        # Second response should be the tool call result
                        tool_response = json.loads(lines[1])
                        if 'result' in tool_response:
                            result = tool_response['result']
                            
                            # Handle MCP response format: content array with text fields
                            if isinstance(result, dict) and 'content' in result:
                                content = result['content']
                                if isinstance(content, list) and len(content) > 0:
                                    # Extract text from first content item
                                    text_content = content[0].get('text', '{}')
                                    try:
                                        # Parse the JSON string inside the text
                                        parsed_content = json.loads(text_content)
                                        print(f"✅ MCP tool {tool_name} succeeded")
                                        return parsed_content
                                    except json.JSONDecodeError:
                                        print(f"❌ Failed to parse MCP content for {tool_name}: {text_content}")
                                        return {"error": f"Invalid JSON in MCP response: {text_content}"}
                            
                            print(f"✅ MCP tool {tool_name} succeeded")
                            return result
                        elif 'error' in tool_response:
                            error_msg = tool_response['error']
                            print(f"❌ MCP tool {tool_name} error: {error_msg}")
                            return {"error": f"Tool error: {error_msg}"}
                    except json.JSONDecodeError as e:
                        print(f"❌ JSON decode error for {tool_name}: {e}")
                        print(f"Raw response: {lines[1]}")
                        return {"error": f"Invalid JSON response: {e}"}
                
                print(f"❌ Unexpected response format for {tool_name}: {stdout}")
                return {"error": f"Unexpected MCP response format"}
                
            except subprocess.TimeoutExpired:
                process.kill()
                print(f"❌ MCP timeout for {tool_name}")
                return {"error": "MCP request timed out after 30 seconds"}
                
        except Exception as e:
            print(f"❌ MCP connection error for {tool_name}: {e}")
            return {"error": f"MCP connection error: {str(e)}"}