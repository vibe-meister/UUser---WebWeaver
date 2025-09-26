#!/usr/bin/env python3
"""
Test uuser-webweaver MCP Server
"""

import json
import subprocess
import sys
from pathlib import Path

def test_playwright_config():
    """Test the Playwright configuration"""
    print(f"🔧 Testing uuser-webweaver Playwright Configuration...")
    
    config_path = Path("playwright-webweaver.config.json")
    if not config_path.exists():
        print("❌ Playwright config file not found")
        return False
    
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        print("✅ Config file is valid JSON")
    except json.JSONDecodeError as e:
        print(f"❌ Config file has invalid JSON: {e}")
        return False
    
    # Check UUser section
    if 'uuser' not in config:
        print("❌ UUser section not found in config")
        return False
    
    uuser_config = config['uuser']
    print("✅ UUser section found")
    
    # Check tools
    if 'tools' in uuser_config:
        tools = uuser_config['tools']
        print(f"✅ uuser-webweaver tools: {len(tools)} items")
        for tool in tools:
            print(f"   - {tool}")
    
    return True

def test_playwright_mcp():
    """Test Playwright MCP server"""
    print("\n🧪 Testing Playwright MCP server...")
    try:
        result = subprocess.run([
            "npx", "@playwright/mcp@latest", 
            "--config", "playwright-webweaver.config.json",
            "--version"
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✅ Playwright MCP server responds correctly")
            print(f"   Version: {result.stdout.strip()}")
            return True
        else:
            print(f"❌ Playwright MCP server error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Playwright MCP server timeout")
        return False
    except Exception as e:
        print(f"❌ Playwright MCP server error: {e}")
        return False

def main():
    """Main test function"""
    print(f"🔧 uuser-webweaver MCP Server Test")
    print("=" * 50)
    
    # Test Playwright config
    if not test_playwright_config():
        print("\n❌ Playwright configuration test failed!")
        sys.exit(1)
    
    # Test Playwright MCP server
    if not test_playwright_mcp():
        print("\n❌ Playwright MCP server test failed!")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print(f"✅ uuser-webweaver MCP Server Test PASSED!")
    print(f"\n🎯 Your uuser-webweaver MCP server is ready!")
    print("📋 Next steps:")
    print("1. Run: python setup_cursor.py")
    print("2. Restart Cursor completely")
    print(f"3. Check for 'uuser-webweaver' in MCP server list")
    print(f"4. All 12 uuser-webweaver tools should be available")

if __name__ == "__main__":
    main()
