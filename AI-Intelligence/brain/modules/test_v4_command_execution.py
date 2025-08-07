#!/usr/bin/env python3
"""
Test v4.0 command execution with Chronos coordination
"""

import sys
import os
from pathlib import Path

# Add paths for imports
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules')
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/foundation_layer/legacy_roman_modules')

def test_v4_command_execution():
    """Test v4.0 command execution with Chronos"""
    try:
        from roman_command_launcher import launch_roman_command
        
        print("🧪 Testing v4.0 Command Execution")
        print("=" * 50)
        
        # Test v3.0 mode (backward compatibility)
        print("\n1. Testing v3.0 Mode (Backward Compatible):")
        result_v3 = launch_roman_command("/test --type unit")
        print(f"   Success: {result_v3['success']}")
        print(f"   Agents: {result_v3.get('agents_spawned', 0)}")
        print(f"   Tokens: {result_v3.get('tokens_used', 0)}")
        print(f"   Layers: {result_v3.get('intelligence_layers', 0)}")
        
        # Test v4.0 mode with Chronos coordination
        print("\n2. Testing v4.0 Mode (Chronos Coordination):")
        context_v4 = {
            'enable_v4': True,
            'per_agent_token_budget': 20000,  # Now 20000 tokens PER AGENT
            'compression_target': 0.4,
            'user_context': 'Testing v4.0 capabilities with Chronos divine coordination'
        }
        
        result_v4 = launch_roman_command("/test --type unit --v4", context_v4)
        print(f"   Success: {result_v4['success']}")
        print(f"   Agents: {result_v4.get('agents_spawned', 0)}")
        print(f"   Tokens: {result_v4.get('tokens_used', 0)}")
        print(f"   Layers: {result_v4.get('intelligence_layers', 0)}")
        print(f"   Recommendations: {len(result_v4.get('recommendations', []))}")
        
        if result_v4.get('recommendations'):
            print("   Recommendations:")
            for rec in result_v4['recommendations']:
                print(f"      • {rec}")
        
        print("\n🎯 v4.0 Execution Test Results:")
        v3_success = result_v3['success']
        v4_success = result_v4['success']
        
        print(f"   v3.0 Compatibility: {'✅ Working' if v3_success else '❌ Failed'}")
        print(f"   v4.0 Enhancement: {'✅ Working' if v4_success else '❌ Failed'}")
        print(f"   Chronos Integration: {'✅ Active' if 'CHRONOS' in str(result_v4.get('recommendations', [])) else '⚠️ Not Detected'}")
        
        return v3_success and v4_success
        
    except Exception as e:
        print(f"❌ v4.0 command execution test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_v4_command_execution()
    sys.exit(0 if success else 1)