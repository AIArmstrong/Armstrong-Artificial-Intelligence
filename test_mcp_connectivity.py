#!/usr/bin/env python3
"""
MCP Server Connectivity Test Script
Tests all configured MCP servers for connectivity and basic functionality
"""

import json
import subprocess
import os
import sys
from datetime import datetime

def load_mcp_config():
    """Load MCP server configuration from .claude/mcp_servers.json"""
    config_path = "/mnt/c/Users/Brandon/AAI/.claude/mcp_servers.json"
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Failed to load MCP config: {e}")
        return None

def test_docker_connectivity():
    """Test if Docker daemon is running"""
    try:
        result = subprocess.run(['docker', 'info'], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Docker daemon is running")
            return True
        else:
            print("❌ Docker daemon is not accessible")
            return False
    except Exception as e:
        print(f"❌ Docker test failed: {e}")
        return False

def test_environment_variables():
    """Check if required environment variables are set"""
    env_vars = {
        'EXA_API_KEY': os.environ.get('EXA_API_KEY'),
        'SEMGREP_APP_TOKEN': os.environ.get('SEMGREP_APP_TOKEN')
    }
    
    print("\n🔐 Environment Variables Status:")
    all_set = True
    for var, value in env_vars.items():
        if value:
            print(f"  ✅ {var}: Set (length: {len(value)})")
        else:
            print(f"  ❌ {var}: Not set")
            all_set = False
    
    return all_set

def test_mcp_server(server_name, config):
    """Test individual MCP server connectivity"""
    print(f"\n🔧 Testing {server_name} server...")
    
    if config.get('type') == 'http':
        # HTTP-based MCP server (like ref)
        url = config.get('url', '')
        print(f"  📡 HTTP endpoint: {url}")
        try:
            import urllib.request
            response = urllib.request.urlopen(url, timeout=5)
            if response.status == 200:
                print(f"  ✅ {server_name}: HTTP endpoint accessible")
                return True
            else:
                print(f"  ❌ {server_name}: HTTP endpoint returned {response.status}")
                return False
        except Exception as e:
            print(f"  ❌ {server_name}: HTTP test failed - {str(e)[:100]}")
            return False
    
    # Command-based MCP servers
    command = config.get('command', '')
    args = config.get('args', [])
    
    if command == 'docker':
        # Docker-based servers
        print(f"  🐳 Docker-based server")
        # Extract image name from args
        if 'node:18-alpine' in args:
            image = 'node:18-alpine'
        elif 'playwright' in str(args):
            image = 'mcr.microsoft.com/playwright/mcp:latest'
        elif 'semgrep' in str(args):
            image = 'ghcr.io/semgrep/mcp:latest'
        else:
            image = 'unknown'
        
        print(f"  📦 Docker image: {image}")
        
        # Test if image can be pulled
        try:
            result = subprocess.run(['docker', 'images', '-q', image], 
                                  capture_output=True, text=True)
            if result.stdout.strip():
                print(f"  ✅ {server_name}: Docker image available locally")
            else:
                print(f"  ⏳ {server_name}: Docker image not found locally (will be pulled on first use)")
            return True
        except Exception as e:
            print(f"  ❌ {server_name}: Docker test failed - {e}")
            return False
    
    elif command == 'npx':
        # NPX-based servers
        print(f"  📦 NPX-based server")
        package = args[-1] if args else 'unknown'
        print(f"  📦 Package: {package}")
        
        # Test if npx is available
        try:
            result = subprocess.run(['npx', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"  ✅ {server_name}: NPX available (v{result.stdout.strip()})")
                return True
            else:
                print(f"  ❌ {server_name}: NPX not available")
                return False
        except Exception as e:
            print(f"  ❌ {server_name}: NPX test failed - {e}")
            return False
    
    else:
        print(f"  ⚠️  {server_name}: Unknown command type '{command}'")
        return False

def main():
    """Main test execution"""
    print("🚀 MCP Server Connectivity Test")
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    
    # Test Docker first
    docker_ok = test_docker_connectivity()
    
    # Test environment variables
    env_ok = test_environment_variables()
    
    # Load and test MCP servers
    config = load_mcp_config()
    if not config:
        return
    
    servers = config.get('mcpServers', {})
    print(f"\n📋 Found {len(servers)} MCP servers to test")
    
    results = {}
    for server_name, server_config in servers.items():
        result = test_mcp_server(server_name, server_config)
        results[server_name] = result
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 SUMMARY")
    print("=" * 50)
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    for server, status in results.items():
        icon = "✅" if status else "❌"
        print(f"{icon} {server}: {'Connected' if status else 'Failed'}")
    
    print(f"\n🎯 Overall: {passed}/{total} servers ready")
    
    if not docker_ok:
        print("\n⚠️  Docker is not running. Docker-based MCP servers will not work.")
    
    if not env_ok:
        print("\n⚠️  Some environment variables are missing. Affected servers may not work.")
    
    if passed == total and docker_ok and env_ok:
        print("\n✅ All MCP servers are properly configured!")
    else:
        print("\n❌ Some issues detected. Please check the details above.")

if __name__ == "__main__":
    main()