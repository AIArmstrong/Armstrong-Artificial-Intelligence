#!/usr/bin/env python3
"""
Test script to verify Chronos v4.0 integration with Roman Command Launcher
"""

import sys
import os
from pathlib import Path

# Add paths for imports
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules')
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/foundation_layer/legacy_roman_modules')

def test_chronos_integration():
    """Test Chronos integration in Roman Command Launcher"""
    try:
        from roman_command_launcher import get_launcher
        
        print("🧪 Testing Chronos v4.0 Integration")
        print("=" * 50)
        
        # Get launcher instance
        launcher = get_launcher()
        print("✅ Roman Command Launcher initialized")
        
        # Check system status
        status = launcher.get_system_status()
        print(f"✅ System status retrieved")
        
        # Check Chronos availability
        chronos_status = status.get('chronos_v4_coordinator', {})
        if chronos_status.get('available'):
            print(f"✅ Chronos v4.0 coordinator available")
            print(f"   Version: {chronos_status.get('version')}")
            print(f"   Modes: {chronos_status.get('coordination_modes')}")
            print(f"   Capabilities: {len(chronos_status.get('capabilities', []))}")
        else:
            print("⚠️  Chronos v4.0 coordinator not available")
            
        # Test command parsing
        command_name, target, focus_tags = launcher.parse_command_args("/test src/ --focus unit")
        print(f"✅ Command parsing works: {command_name}, {target}, {focus_tags}")
        
        print("\n🎯 Integration Test Results:")
        print(f"   Roman Launcher: ✅ Working")
        print(f"   Chronos v4.0: {'✅ Available' if chronos_status.get('available') else '⚠️ Not Available'}")
        print(f"   Command Parsing: ✅ Working")
        print(f"   System Status: ✅ Working")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_chronos_integration()
    sys.exit(0 if success else 1)