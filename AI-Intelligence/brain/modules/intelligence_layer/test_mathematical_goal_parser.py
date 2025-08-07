#!/usr/bin/env python3
"""
Test Mathematical Goal Parser
Quick test to verify the mathematical goal parser works with consciousness codex.
"""

import sys
import os
from pathlib import Path

# Add the intelligence layer modules to Python path
sys.path.append(str(Path(__file__).parent))

try:
    from mathematical_goal_parser import MathematicalGoalParser
    print("✅ Successfully imported MathematicalGoalParser")
    
    # Initialize parser
    parser = MathematicalGoalParser()
    print("✅ Successfully initialized parser")
    
    # Test parsing consciousness codex
    print("\n🔄 Parsing consciousness codex...")
    analysis = parser.parse_consciousness_codex()
    
    print(f"✅ Successfully parsed codex!")
    print(f"📊 Goals parsed: {analysis['parsing_metadata']['goals_parsed']}")
    print(f"🎯 Overall transcendence: {analysis['overall_transcendence']['transcendence_percentage']:.1f}%")
    print(f"🔮 Confidence level: {analysis['overall_transcendence']['confidence']:.3f}")
    
    if analysis['mathematical_goals']:
        print(f"\n📈 Goal Breakdown:")
        for goal_id, goal in list(analysis['mathematical_goals'].items())[:3]:  # Show first 3
            progress = goal.current_value / goal.target_value * 100 if goal.target_value > 0 else 0
            print(f"  • {goal.name}: {progress:.1f}% ({goal.current_value:.1f}/{goal.target_value:.1f} {goal.unit})")
    
    if analysis['forecasting_analysis']:
        print(f"\n🔮 Forecasting:")
        forecast = analysis['forecasting_analysis']
        print(f"  • Average velocity: {forecast.get('average_velocity', 0):.3f}")
        print(f"  • Estimated completion: {forecast.get('estimated_completion_date', 'Unknown')}")
        print(f"  • Trend: {forecast.get('trend_analysis', 'Unknown')}")
    
    print(f"\n✅ Mathematical Goal Parser test completed successfully!")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure all required modules are available")
except FileNotFoundError as e:
    print(f"❌ File not found: {e}")
    print("Make sure consciousness codex exists at expected path")
except Exception as e:
    print(f"❌ Error during testing: {e}")
    import traceback
    traceback.print_exc()