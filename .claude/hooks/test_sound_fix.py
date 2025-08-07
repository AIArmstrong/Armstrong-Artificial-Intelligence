#!/usr/bin/env python3
"""
Test script to verify the sound hook fix works properly.
"""

import sys
import time
from pathlib import Path

# Add the hooks directory to path so we can import sound_player
sys.path.append(str(Path(__file__).parent))

from sound_player import AAISoundPlayer

def test_sound_playback():
    """Test the improved sound playback system."""
    print("🔧 Testing AAI Sound Hook Fix")
    print("=" * 50)
    
    player = AAISoundPlayer()
    
    print(f"Sound file path: {player.sound_path}")
    print(f"Windows path: {player.windows_path}")
    print(f"File exists: {player.sound_path.exists()}")
    
    if not player.sound_path.exists():
        print("❌ ERROR: Sound file not found!")
        return False
    
    print("\n🎵 Starting sound playback test...")
    start_time = time.time()
    
    success = player.play()
    
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"\n📊 Test Results:")
    print(f"   Success: {'✅ YES' if success else '❌ NO'}")
    print(f"   Duration: {duration:.2f} seconds")
    print(f"   Expected: ~2-4 seconds for full playback")
    
    if success and duration >= 1.5:
        print("\n🎉 SUCCESS: Sound hook fix is working properly!")
        print("   The sound should now play completely without cutting off.")
        return True
    elif success and duration < 1.5:
        print("\n⚠️  WARNING: Sound played but duration seems short.")
        print("   The sound might still be cutting off early.")
        return False
    else:
        print("\n❌ FAILED: Sound playback failed completely.")
        return False

if __name__ == '__main__':
    success = test_sound_playback()
    sys.exit(0 if success else 1)