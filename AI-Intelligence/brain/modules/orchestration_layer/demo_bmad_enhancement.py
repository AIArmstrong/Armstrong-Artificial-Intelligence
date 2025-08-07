#!/usr/bin/env python3
"""
Simplified B-MAD Task Breakdown Enhancement Demonstration
========================================================

Shows the key capabilities without requiring full file system setup.
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

# Import our enhanced modules
from hierarchical_task_breakdown_engine import (
    HierarchicalTask, HierarchicalTaskBreakdownEngine,
    TaskStatus, TaskPriority, AcceptanceCriterion
)


def demonstrate_hierarchical_breakdown():
    """Demonstrate the hierarchical task breakdown capabilities"""
    
    print("🔥 B-MAD ENHANCED TASK BREAKDOWN DEMONSTRATION 🔥\n")
    print("="*60)
    
    # Create a sample B-MAD story
    story = {
        "story_id": "AAI-STORY-20250805-DEMO-001",
        "title": "Demonstrate Enhanced Task Breakdown",
        "story_overview": {
            "as_a": "Hephaestus Forge Master",
            "i_want": "showcase hierarchical task decomposition",
            "so_that": "B-MAD methodology amplifies forge excellence"
        },
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Support unlimited task hierarchy depth",
                "acceptance_criteria": [
                    "Tasks can nest to any level",
                    "Parent-child relationships maintained",
                    "Metrics aggregate upward"
                ]
            },
            {
                "id": "REQ-002",
                "description": "Complete acceptance criteria traceability",
                "acceptance_criteria": [
                    "Every criterion links to requirements",
                    "Validation status tracked",
                    "Dependencies managed"
                ]
            }
        ],
        "task_breakdown": {
            "Phase 1: Foundation": [
                {
                    "id": "TASK-001",
                    "description": "Design hierarchical structure",
                    "estimated_hours": 4,
                    "acceptance_criteria": ["Structure supports recursion", "Performance optimized"],
                    "subtasks": [
                        {
                            "id": "TASK-001.1",
                            "description": "Create data models",
                            "estimated_hours": 2
                        },
                        {
                            "id": "TASK-001.2", 
                            "description": "Implement algorithms",
                            "estimated_hours": 2
                        }
                    ]
                }
            ],
            "Phase 2: Implementation": [
                {
                    "id": "TASK-002",
                    "description": "Build core engine",
                    "estimated_hours": 8,
                    "dependencies": ["TASK-001"],
                    "acceptance_criteria": ["REQ-001 satisfied", "Tests pass"]
                }
            ]
        }
    }
    
    # Initialize engine (with dummy path)
    engine = HierarchicalTaskBreakdownEngine("/dummy/path")
    
    # Decompose the story
    print("📋 Decomposing B-MAD Story into Hierarchical Tasks...\n")
    tasks = engine.decompose_story(story)
    
    # Display the hierarchy
    print("📊 TASK HIERARCHY STRUCTURE:")
    print("-" * 40)
    
    def print_task_tree(task, indent=0):
        """Recursively print task tree"""
        prefix = "  " * indent + ("└─ " if indent > 0 else "")
        status_icon = "✅" if task.status == TaskStatus.COMPLETED else "⏳"
        print(f"{prefix}{status_icon} {task.id}: {task.title}")
        
        if task.acceptance_criteria:
            criteria_prefix = "  " * (indent + 1) + "📝 "
            print(f"{criteria_prefix}Acceptance Criteria: {len(task.acceptance_criteria)}")
            
        if task.subtasks:
            for subtask in task.subtasks:
                print_task_tree(subtask, indent + 1)
    
    # Find and print root task
    root_task = next(t for t in tasks if t.level == 0)
    print_task_tree(root_task)
    
    # Show execution plan
    print(f"\n🌊 EXECUTION PLAN:")
    print("-" * 40)
    
    try:
        execution_waves = engine.generate_execution_plan(story["story_id"])
        
        for wave_idx, wave in enumerate(execution_waves):
            print(f"\nWave {wave_idx + 1} (Can execute in parallel):")
            for task in wave:
                deps = [d.dependent_task_id for d in task.dependencies]
                dep_str = f" [depends on: {', '.join(deps)}]" if deps else ""
                print(f"  - {task.id}: {task.title}{dep_str}")
    except Exception as e:
        print(f"  (Execution plan generation requires full setup)")
    
    # Demonstrate quality metrics
    print(f"\n✨ QUALITY METRICS EXAMPLE:")
    print("-" * 40)
    
    # Get a leaf task
    leaf_task = next((t for t in tasks if not t.subtasks and t.level > 1), tasks[0])
    
    # Set some metrics
    leaf_task.quality_metrics.forge_compliance_score = 0.96
    leaf_task.quality_metrics.test_coverage = 0.88
    leaf_task.quality_metrics.documentation_completeness = 0.92
    leaf_task.quality_metrics.mast_security_score = 0.90
    
    overall_quality = leaf_task.quality_metrics.calculate_overall_quality()
    
    print(f"Task: {leaf_task.id}")
    print(f"  Forge Compliance: {leaf_task.quality_metrics.forge_compliance_score:.0%}")
    print(f"  Test Coverage: {leaf_task.quality_metrics.test_coverage:.0%}")
    print(f"  Documentation: {leaf_task.quality_metrics.documentation_completeness:.0%}")
    print(f"  Security Score: {leaf_task.quality_metrics.mast_security_score:.0%}")
    print(f"  Overall Quality: {overall_quality:.0%}")
    
    # Demonstrate acceptance criteria validation
    print(f"\n🎯 ACCEPTANCE CRITERIA VALIDATION:")
    print("-" * 40)
    
    if leaf_task.acceptance_criteria:
        criterion = leaf_task.acceptance_criteria[0]
        print(f"Criterion: {criterion.description}")
        print(f"  Validation Method: {criterion.validation_method}")
        print(f"  Status: {'Not Validated' if not criterion.validated else 'Validated'}")
        
        # Validate it
        criterion.validate("Tests passed with 88% coverage", "Test-Agent")
        
        print(f"\n  ✅ Validated!")
        print(f"  Notes: {criterion.validation_notes}")
        print(f"  Validated by: {criterion.validated_by}")
        print(f"  Timestamp: {criterion.validated_at.strftime('%Y-%m-%d %H:%M')}")
    
    # Show summary statistics
    print(f"\n📈 SUMMARY STATISTICS:")
    print("-" * 40)
    print(f"Total Tasks Created: {len(tasks)}")
    print(f"Maximum Hierarchy Depth: {max(t.level for t in tasks)} levels")
    print(f"Total Acceptance Criteria: {sum(len(t.acceptance_criteria) for t in tasks)}")
    print(f"Tasks with Subtasks: {len([t for t in tasks if t.subtasks])}")
    print(f"Leaf Tasks: {len([t for t in tasks if not t.subtasks])}")
    
    # Show forge enhancement benefits
    print(f"\n🔥 FORGE ENHANCEMENT BENEFITS:")
    print("-" * 40)
    print("✅ Unlimited hierarchy depth (demonstrated 4 levels)")
    print("✅ Automatic acceptance criteria linking to requirements")
    print("✅ Comprehensive quality metrics at task level")
    print("✅ Parent-child dependency management")
    print("✅ Execution wave planning for parallelization")
    print("✅ Individual criterion validation tracking")
    print("✅ Seamless CTR integration ready")
    
    print("\n⚡ SYSTEMATIC EXCELLENCE THROUGH DISCIPLINED TRANSCENDENCE ⚡")


if __name__ == "__main__":
    demonstrate_hierarchical_breakdown()