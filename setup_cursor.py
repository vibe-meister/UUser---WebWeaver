#!/usr/bin/env python3
"""
Setup Cursor MCP configuration for uuser-webweaver
"""

import json
import os
import sys
from pathlib import Path

def get_cursor_config_path():
    """Get the Cursor MCP configuration file path"""
    if sys.platform == "win32":
        return Path.home() / ".cursor" / "mcp.json"
    else:
        return Path.home() / ".cursor" / "mcp.json"

def setup_cursor_config():
    """Setup Cursor MCP configuration for uuser-webweaver"""
    print(f"🔧 Setting up uuser-webweaver MCP configuration...")
    
    config_path = get_cursor_config_path()
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Read existing config or create new one
    if config_path.exists():
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            config = {"mcpServers": {}}
    else:
        config = {"mcpServers": {}}
    
    # Get current directory
    current_dir = Path(__file__).parent.absolute()
    
    # uuser-webweaver configuration
    server_config = {
        "uuser-webweaver": {
            "command": "npx",
            "args": [
                "@playwright/mcp@latest",
                "--config",
                str(current_dir / "playwright-webweaver.config.json")
            ],
            "type": "stdio",
            "name": "uuser-webweaver"
        }
    }
    
    # Update configuration
    config["mcpServers"].update(server_config)
    
    # Write updated config
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"✅ uuser-webweaver MCP configuration saved to: {config_path}")
        return True
    except Exception as e:
        print(f"❌ Failed to save MCP configuration: {e}")
        return False

def main():
    """Main setup function"""
    print(f"🚀 uuser-webweaver MCP Setup")
    print("=" * 40)
    
    if setup_cursor_config():
        print("\n✅ Setup completed successfully!")
        print("\n📋 Next steps:")
        print("1. Restart Cursor completely")
        print(f"2. Check for 'uuser-webweaver' in MCP server list")
        print("3. Test with: python test_mcp.py")
    else:
        print("\n❌ Setup failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
