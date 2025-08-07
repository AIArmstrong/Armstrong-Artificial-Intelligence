#!/usr/bin/env python3
"""
Story Lifecycle Test Demonstration

This script demonstrates the complete story lifecycle from Draft → Done
with CTR integration and forge compliance validation.

Created: 2025-08-05
Author: Hephaestus - B-MAD Enhanced Divine Forge
"""

import asyncio
from datetime import datetime
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from orchestration_layer.story_file_integration import (
    StoryFileManager, StoryStatus, AAIStoryFile, 
    ForgeBlueprint, validate_story_forge_compliance
)


async def demonstrate_story_lifecycle():
    """
    Demonstrate complete story lifecycle with forge compliance.
    """
    print("🔥 B-MAD ENHANCED FORGE - STORY LIFECYCLE DEMONSTRATION")
    print("=" * 60)
    
    # Initialize story manager
    manager = StoryFileManager()
    
    # Step 1: Create a new story in DRAFT status
    print("\n📝 STEP 1: Creating new story in DRAFT status...")
    
    story_data = {
        "epic": "SYSTEM-ENHANCEMENT",
        "title": "Implement Advanced Error Recovery System",
        "overview": {
            "as_a": "system administrator",
            "i_want": "automatic error recovery with pattern learning",
            "so_that": "system reliability increases through self-healing capabilities"
        },
        "divine_alignment": {
            "transcendence_goal": "Achieve autonomous system resilience through intelligent error handling",
            "intelligence_integration": "YAML learning system for error pattern recognition",
            "forge_excellence": "100% error handling coverage with MAST validation"
        },
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Detect and categorize system errors automatically",
                "acceptance_criteria": [
                    "All errors are caught and logged",
                    "Error patterns are identified and stored",
                    "Similar errors trigger learned recovery protocols"
                ],
                "bmad_compliance": "Comprehensive error handling is mandatory"
            },
            {
                "id": "REQ-002",
                "description": "Implement self-healing recovery protocols",
                "acceptance_criteria": [
                    "Recovery attempts are logged with outcomes",
                    "Success rate improves over time through learning",
                    "Manual intervention required only for novel errors"
                ],
                "aai_module_integration": "Uses problem-echoes.yaml for pattern storage"
            }
        ],
        "task_breakdown": [
            {
                "id": "TASK-001",
                "description": "Design error categorization taxonomy",
                "phase": "Foundation",
                "estimated_hours": 3,
                "dependencies": [],
                "ctr_status": "pending"
            },
            {
                "id": "TASK-002",
                "description": "Implement error detection middleware",
                "phase": "Core",
                "estimated_hours": 6,
                "dependencies": ["TASK-001"],
                "forge_standards": "Must include comprehensive logging",
                "ctr_status": "pending"
            },
            {
                "id": "TASK-003",
                "description": "Build recovery protocol engine",
                "phase": "Core",
                "estimated_hours": 8,
                "dependencies": ["TASK-002"],
                "acceptance_criteria": "95% success rate on known error patterns",
                "ctr_status": "pending"
            },
            {
                "id": "TASK-004",
                "description": "Integration testing with MAST validation",
                "phase": "Validation",
                "estimated_hours": 4,
                "dependencies": ["TASK-003"],
                "quality_gates": ["Security review", "Performance benchmarks"],
                "ctr_status": "pending"
            }
        ]
    }
    
    story = manager.create_story(story_data)
    print(f"✅ Created story: {story.story_id}")
    print(f"   Initial status: {story.status.value}")
    print(f"   Forge compliance: {story.forge_compliance_score:.2%}")
    
    # Step 2: Validate forge compliance
    print("\n🔍 STEP 2: Validating forge compliance...")
    
    validation_report = validate_story_forge_compliance(story)
    print(f"   Overall compliance: {validation_report['overall_score']:.2%}")
    print(f"   ✅ Passed checks: {', '.join(validation_report['passed_checks'])}")
    
    if validation_report['failed_checks']:
        print(f"   ❌ Failed checks: {', '.join(validation_report['failed_checks'])}")
    
    if validation_report['recommendations']:
        print("   📋 Recommendations:")
        for rec in validation_report['recommendations']:
            print(f"      - {rec}")
    
    # Step 3: Approve the story
    print("\n✅ STEP 3: Approving story for implementation...")
    
    if manager.update_story_status(story.story_id, StoryStatus.APPROVED):
        print("   Story approved successfully!")
        print(f"   Approved date: {datetime.now().isoformat()}")
        
        # Show CTR task that would be created
        ctr_task = story.to_ctr_format()
        print(f"\n   📋 CTR Task Created:")
        print(f"      Title: {ctr_task.title}")
        print(f"      Priority: {ctr_task.priority}")
        print(f"      Tags: {', '.join(ctr_task.tags)}")
    else:
        print("   ❌ Approval failed - check forge compliance!")
        return
    
    # Step 4: Move to IN_PROGRESS
    print("\n⚡ STEP 4: Starting implementation (IN_PROGRESS)...")
    
    if manager.update_story_status(story.story_id, StoryStatus.IN_PROGRESS):
        print("   Story moved to IN_PROGRESS!")
        print("   Individual tasks expanded to CTR:")
        
        # Show expanded tasks
        expanded_tasks = story.expand_to_ctr_tasks()
        for task in expanded_tasks:
            print(f"      - {task.title} [{task.status}]")
    
    # Step 5: Simulate task completion
    print("\n🏗️ STEP 5: Simulating task completion...")
    
    # In real implementation, this would happen through CTR sync
    # Here we'll update the story directly for demonstration
    story = manager.load_story(story.story_id)
    
    # Mark tasks as completed
    for task in story.task_breakdown:
        task["ctr_status"] = "completed"
        print(f"   ✅ Completed: {task['description']}")
    
    # Update dev record
    story.dev_agent_record = {
        "agent_model": "Claude-Sonnet-4-20250514-Hephaestus-Enhanced",
        "implementation_sessions": [{
            "date": datetime.now().isoformat(),
            "duration": 4.5,
            "tasks_completed": ["TASK-001", "TASK-002", "TASK-003", "TASK-004"],
            "forge_compliance": 0.98,
            "issues_encountered": ["Initial error taxonomy too broad"],
            "resolutions_applied": ["Refined taxonomy to 5 core categories"]
        }],
        "quality_metrics": {
            "test_coverage": 0.92,
            "forge_standards_compliance": 0.98,
            "mast_security_score": 0.95,
            "performance_benchmarks": {
                "error_detection_latency_ms": 3,
                "recovery_success_rate": 0.96
            }
        }
    }
    
    # Recalculate compliance with completed data
    story.calculate_forge_compliance()
    manager._save_story_file(story)
    
    # Step 6: Complete the story
    print("\n🎉 STEP 6: Marking story as DONE...")
    
    if manager.update_story_status(story.story_id, StoryStatus.DONE):
        print("   Story completed successfully!")
        print(f"   Final forge compliance: {story.forge_compliance_score:.2%}")
        print(f"   Completed date: {datetime.now().isoformat()}")
        
        # Show final CTR task
        final_ctr_task = story.to_ctr_format()
        print(f"\n   📊 Final CTR Status:")
        print(f"      Status: {final_ctr_task.status}")
        print(f"      Description includes: Progress: 4/4 tasks")
    else:
        print("   ❌ Completion failed - check task status!")
    
    # Summary
    print("\n" + "=" * 60)
    print("📈 STORY LIFECYCLE SUMMARY:")
    print(f"   Story ID: {story.story_id}")
    print(f"   Duration: Draft → Done in demonstration")
    print(f"   Final Compliance: {story.forge_compliance_score:.2%}")
    print(f"   Tasks Completed: {len(story.task_breakdown)}")
    print("\n✨ B-MAD Enhanced Forge - Systematic Excellence Achieved!")


async def test_validation_edge_cases():
    """Test various validation scenarios."""
    print("\n\n🧪 TESTING VALIDATION EDGE CASES")
    print("=" * 60)
    
    manager = StoryFileManager()
    
    # Test 1: Story with missing acceptance criteria
    print("\n❌ Test 1: Story without acceptance criteria...")
    
    invalid_story_data = {
        "epic": "TEST",
        "title": "Invalid Story - No Acceptance Criteria",
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Requirement without criteria"
                # Missing acceptance_criteria
            }
        ]
    }
    
    invalid_story = manager.create_story(invalid_story_data)
    print(f"   Forge compliance: {invalid_story.forge_compliance_score:.2%}")
    
    # Try to approve - should fail
    if not manager.update_story_status(invalid_story.story_id, StoryStatus.APPROVED):
        print("   ✅ Correctly rejected approval due to low compliance")
    
    # Test 2: Story with incomplete tasks trying to complete
    print("\n❌ Test 2: Attempting to complete story with pending tasks...")
    
    incomplete_story_data = {
        "epic": "TEST",
        "title": "Story with Incomplete Tasks",
        "overview": {
            "as_a": "tester",
            "i_want": "to test validation",
            "so_that": "edge cases are handled"
        },
        "functional_requirements": [{
            "id": "REQ-001",
            "description": "Test requirement",
            "acceptance_criteria": ["Test passes"]
        }],
        "task_breakdown": [
            {
                "id": "TASK-001",
                "description": "Incomplete task",
                "ctr_status": "pending"  # Not completed
            }
        ]
    }
    
    incomplete_story = manager.create_story(incomplete_story_data)
    
    # Force to IN_PROGRESS for testing
    incomplete_story.status = StoryStatus.IN_PROGRESS
    incomplete_story.calculate_forge_compliance()
    manager._save_story_file(incomplete_story)
    
    # Try to complete - should fail
    if not manager.update_story_status(incomplete_story.story_id, StoryStatus.DONE):
        print("   ✅ Correctly prevented completion with pending tasks")
    
    print("\n✨ Validation edge cases completed!")


if __name__ == "__main__":
    # Run demonstrations
    asyncio.run(demonstrate_story_lifecycle())
    asyncio.run(test_validation_edge_cases())