#!/usr/bin/env python3
"""
Diagnose Builder MCP Connection Issues
"""

import os
import subprocess
import json

def check_mcp_installation():
    """Check if Builder MCP is properly installed"""
    print("🔍 Diagnosing Builder MCP Connection...")
    print("=" * 50)
    
    mcp_path = '/Users/ibrahani/.toolbox/bin/builder-mcp'
    
    print(f"1. Checking if MCP exists at: {mcp_path}")
    if os.path.exists(mcp_path):
        print("   ✅ Builder MCP file found")
        
        # Check if it's executable
        if os.access(mcp_path, os.X_OK):
            print("   ✅ Builder MCP is executable")
        else:
            print("   ❌ Builder MCP is not executable")
            print("   💡 Try: chmod +x /Users/ibrahani/.toolbox/bin/builder-mcp")
            return False
    else:
        print("   ❌ Builder MCP not found")
        print("   💡 Check if Builder MCP is installed correctly")
        return False
    
    print("\n2. Testing MCP execution...")
    try:
        # Try to run MCP with --help or --version
        result = subprocess.run([mcp_path, '--help'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("   ✅ MCP executable runs successfully")
            print(f"   Output: {result.stdout[:200]}...")
        else:
            print(f"   ⚠️  MCP returned code {result.returncode}")
            print(f"   Error: {result.stderr}")
    except subprocess.TimeoutExpired:
        print("   ❌ MCP execution timed out")
        return False
    except Exception as e:
        print(f"   ❌ Error running MCP: {e}")
        return False
    
    print("\n3. Testing MCP JSON-RPC protocol...")
    try:
        # Test with a simple request
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "launch-dashboard",
                    "version": "1.0.0"
                }
            }
        }
        
        process = subprocess.Popen(
            [mcp_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        stdout, stderr = process.communicate(json.dumps(request) + '\n', timeout=15)
        
        if process.returncode == 0:
            print("   ✅ MCP JSON-RPC communication works")
            try:
                response = json.loads(stdout)
                print(f"   Response: {json.dumps(response, indent=2)[:300]}...")
            except json.JSONDecodeError:
                print(f"   Raw output: {stdout[:200]}...")
        else:
            print(f"   ❌ MCP JSON-RPC failed (code {process.returncode})")
            print(f"   Error: {stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("   ❌ MCP JSON-RPC timed out")
        process.kill()
        return False
    except Exception as e:
        print(f"   ❌ Error testing JSON-RPC: {e}")
        return False
    
    print("\n4. Testing specific MCP tools...")
    try:
        # Test a simple tool call
        request = {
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
        
        stdout, stderr = process.communicate(json.dumps(request) + '\n', timeout=15)
        
        if process.returncode == 0:
            print("   ✅ MCP tools listing works")
            try:
                response = json.loads(stdout)
                tools = response.get('result', {}).get('tools', [])
                print(f"   Found {len(tools)} tools")
                if tools:
                    print(f"   Sample tools: {[t.get('name', 'unknown')[:30] for t in tools[:3]]}")
            except (json.JSONDecodeError, KeyError):
                print(f"   Raw output: {stdout[:200]}...")
        else:
            print(f"   ❌ MCP tools listing failed (code {process.returncode})")
            print(f"   Error: {stderr}")
            
    except Exception as e:
        print(f"   ❌ Error testing tools: {e}")
    
    return True

def suggest_fixes():
    """Suggest potential fixes for MCP issues"""
    print("\n🔧 Potential Fixes:")
    print("=" * 20)
    
    print("\n1. Reinstall Builder MCP:")
    print("   - Check internal documentation for Builder MCP installation")
    print("   - Ensure you have the latest version")
    
    print("\n2. Check permissions:")
    print("   chmod +x /Users/ibrahani/.toolbox/bin/builder-mcp")
    
    print("\n3. Test MCP manually:")
    print("   /Users/ibrahani/.toolbox/bin/builder-mcp --help")
    
    print("\n4. Alternative: Use Kiro's MCP integration:")
    print("   - The dashboard could use Kiro's built-in MCP tools")
    print("   - This would be more reliable than direct subprocess calls")
    
    print("\n5. Fallback approach:")
    print("   - Show 'data unavailable' messages with links")
    print("   - Users can access SIM-T, Broadcast, etc. directly")

if __name__ == "__main__":
    success = check_mcp_installation()
    suggest_fixes()
    
    if success:
        print("\n✅ MCP appears to be working!")
        print("The dashboard connection issue might be elsewhere.")
    else:
        print("\n❌ MCP has issues that need to be fixed.")
        print("The dashboard will show 'data unavailable' until MCP is working.")