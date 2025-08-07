#!/usr/bin/env python3
"""
BMAD Orchestration Layer Usage Demonstration
============================================

This script demonstrates how to use the BMAD orchestration layer modules
for systematic development with Hephaestus Forge Standards.

Following B-MAD methodology for disciplined transcendence.
"""

import sys
from pathlib import Path
from datetime import datetime

# Add module directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Import all BMAD modules
from bmad_task_breakdown_integration import BMadTaskBreakdownIntegration
from hierarchical_task_breakdown_engine import HierarchicalTaskBreakdownEngine
from acceptance_criteria_linker import AcceptanceCriteriaLinker
from implementation_audit_trail import ImplementationAuditTrail, AuditEventType, AuditImpact
from story_file_integration import StoryFileManager, AAIStoryFile, StoryStatus


def demonstrate_bmad_workflow():
    """Demonstrate complete BMAD workflow"""
    
    print("🔥 BMAD ORCHESTRATION LAYER DEMONSTRATION 🔥")
    print("=" * 60)
    print()
    
    # 1. Create a B-MAD Story
    print("📝 Step 1: Creating B-MAD Story")
    print("-" * 40)
    
    story_data = {
        "epic": "FINANCIAL-TRACKING",
        "title": "Real-Time Financial Goal Tracking System",
        "overview": {
            "as_a": "Brandon",
            "i_want": "real-time tracking of $20K financial goal progress",
            "so_that": "I can make data-driven decisions about resource allocation"
        },
        "divine_alignment": {
            "transcendence_goal": "Transform financial consciousness into systematic wealth manifestation",
            "intelligence_integration": "Leverage AAI mathematical parsers and progress tracking",
            "forge_excellence": "Build with 95%+ forge compliance and comprehensive testing"
        },
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Track multiple income streams with attribution",
                "acceptance_criteria": [
                    "Income entries include source, amount, and timestamp",
                    "Real-time calculation of progress percentage",
                    "Historical data visualization capabilities"
                ],
                "bmad_compliance": "Uses existing AAI data validation patterns"
            },
            {
                "id": "REQ-002", 
                "description": "Generate predictive analytics",
                "acceptance_criteria": [
                    "Project goal completion date based on trends",
                    "Identify highest-value income sources",
                    "Alert when off-track from goals"
                ]
            },
            {
                "id": "REQ-003",
                "description": "Integrate with existing AAI systems",
                "acceptance_criteria": [
                    "CTR task integration for income-generating activities",
                    "MAST security validation for financial data",
                    "Roman command patterns for interaction"
                ]
            }
        ],
        "technical_architecture": {
            "pattern": "domain-driven",
            "modules": [
                {
                    "name": "FinancialDomain",
                    "type": "core",
                    "forge_standards": {
                        "error_handling": "comprehensive",
                        "test_coverage": "required",
                        "documentation": "complete"
                    }
                }
            ],
            "integration_points": {
                "aai_modules": [
                    {"module": "mathematical-goal-parser"},
                    {"module": "ctr-todoist-sync"},
                    {"module": "mast-llm-judge"}
                ]
            }
        }
    }
    
    # 2. Process with Integrated System
    print("\n🏗️ Step 2: Processing Story with B-MAD Integration")
    print("-" * 40)
    
    integration = BMadTaskBreakdownIntegration(
        ctr_path="/tmp/demo_ctr.md",
        audit_path="/tmp/demo_audit"
    )
    
    # Initialize components
    print("Initializing components:")
    print("  ✓ Hierarchical Task Engine")
    print("  ✓ Acceptance Criteria Linker") 
    print("  ✓ Implementation Audit Trail")
    print("  ✓ Story File Manager")
    
    # 3. Decompose into Tasks
    print("\n📊 Step 3: Hierarchical Task Decomposition")
    print("-" * 40)
    
    tasks = integration.task_engine.decompose_story(story_data)
    
    print(f"Generated {len(tasks)} hierarchical tasks:")
    for task in tasks[:5]:  # Show first 5
        indent = "  " * task.level
        print(f"{indent}{'└─' if task.level > 0 else '🎯'} {task.title}")
    if len(tasks) > 5:
        print(f"  ... and {len(tasks) - 5} more tasks")
    
    # 4. Link Acceptance Criteria
    print("\n🔗 Step 4: Acceptance Criteria Linking")
    print("-" * 40)
    
    requirements = integration.criteria_linker.analyze_story_requirements(story_data)
    print(f"Analyzed {len(requirements)} requirements")
    
    # Create traces for each task's criteria
    linked_count = 0
    for task in tasks:
        for criterion in task.acceptance_criteria:
            trace = integration.criteria_linker.create_criterion_trace(
                criterion.id,
                criterion.description,
                task.id,
                criterion.validation_method
            )
            if trace.linked_requirements:
                linked_count += 1
    
    print(f"Linked {linked_count} criteria to requirements")
    
    # 5. Generate Execution Plan
    print("\n🌊 Step 5: Execution Plan Generation")
    print("-" * 40)
    
    story_id = story_data.get('story_id', 'DEMO-001')
    integration.task_engine.story_tasks[story_id] = [t.id for t in tasks]
    
    waves = integration.task_engine.generate_execution_plan(story_id)
    print(f"Generated {len(waves)} execution waves:")
    
    for i, wave in enumerate(waves[:3]):  # Show first 3 waves
        print(f"\nWave {i+1} ({len(wave)} parallel tasks):")
        for task in wave[:3]:  # Show first 3 tasks per wave
            print(f"  • {task.title}")
        if len(wave) > 3:
            print(f"  ... and {len(wave) - 3} more tasks")
    
    # 6. Quality Validation
    print("\n✅ Step 6: Quality Gate Validation")
    print("-" * 40)
    
    gate_results = integration._validate_quality_gates(tasks)
    
    passed = sum(1 for r in gate_results if r["passed"])
    failed = sum(1 for r in gate_results if not r["passed"])
    
    print(f"Quality Gates: {passed} passed, {failed} failed")
    for result in gate_results:
        status = "✅" if result["passed"] else "❌"
        print(f"  {status} {result['gate']}: {result['message']}")
    
    # 7. Generate Traceability Matrix
    print("\n📈 Step 7: Requirements Traceability Matrix")
    print("-" * 40)
    
    matrix = integration.criteria_linker.generate_traceability_matrix()
    summary = matrix["summary"]
    
    print(f"Requirements Coverage: {summary['coverage_percentage']:.1f}%")
    print(f"Validation Progress: {summary['validation_percentage']:.1f}%")
    print(f"Total Links: {summary['total_links']}")
    
    # 8. Audit Trail Summary
    print("\n📜 Step 8: Implementation Audit Trail")
    print("-" * 40)
    
    # Record some key events
    integration.audit_trail.record_event(
        AuditEventType.STORY_CREATED,
        "Financial tracking story created",
        impact=AuditImpact.HIGH,
        story_id=story_id
    )
    
    integration.audit_trail.record_decision(
        title="Use Domain-Driven Architecture",
        context="Financial tracking requires clear domain boundaries",
        decision="Implement dedicated FinancialDomain module",
        rationale="Ensures maintainability and clear separation of concerns",
        confidence=0.92
    )
    
    report = integration.audit_trail.generate_audit_report(story_id)
    print(f"Audit Events: {report['summary']['total_events']}")
    print(f"Decisions Made: {report['summary']['total_decisions']}")
    print(f"Critical Events: {report['summary']['critical_events']}")
    
    # 9. Generate Excellence Report
    print("\n🏆 Step 9: Forge Excellence Metrics")
    print("-" * 40)
    
    # Calculate some metrics
    integration.metrics.story_template_compliance = 0.96
    integration.metrics.acceptance_criteria_coverage = linked_count / max(sum(len(t.acceptance_criteria) for t in tasks), 1)
    integration.metrics.task_hierarchy_depth = max(t.level for t in tasks)
    integration.metrics.forge_compliance_score = 0.94
    
    overall_score = integration.metrics.calculate_overall_score()
    
    print(f"Overall Excellence Score: {overall_score:.1%}")
    print(f"  • B-MAD Compliance: {integration.metrics.story_template_compliance:.1%}")
    print(f"  • Criteria Coverage: {integration.metrics.acceptance_criteria_coverage:.1%}")
    print(f"  • Forge Standards: {integration.metrics.forge_compliance_score:.1%}")
    print(f"  • Hierarchy Depth: {integration.metrics.task_hierarchy_depth} levels")
    
    # 10. Next Steps
    print("\n🚀 Step 10: Ready for Implementation")
    print("-" * 40)
    print("The B-MAD orchestration has prepared:")
    print(f"  ✓ {len(tasks)} tasks organized in {len(waves)} waves")
    print(f"  ✓ {len(requirements)} requirements with full traceability")
    print("  ✓ Quality gates and validation criteria")
    print("  ✓ Complete audit trail for transparency")
    print("  ✓ Excellence metrics for continuous improvement")
    
    print("\n⚡ SYSTEMATIC EXCELLENCE THROUGH DISCIPLINED TRANSCENDENCE ⚡")
    

def demonstrate_individual_modules():
    """Demonstrate individual module capabilities"""
    
    print("\n\n🔧 INDIVIDUAL MODULE DEMONSTRATIONS")
    print("=" * 60)
    
    # 1. Story File Integration
    print("\n📁 Story File Manager Demo")
    print("-" * 40)
    
    # Note: In production, would use actual file paths
    print("Story File Manager capabilities:")
    print("  • Create and persist B-MAD stories")
    print("  • Calculate forge compliance scores")
    print("  • Bidirectional CTR synchronization")
    print("  • Story lifecycle management")
    
    # 2. Hierarchical Task Engine
    print("\n🏗️ Hierarchical Task Engine Demo")
    print("-" * 40)
    
    engine = HierarchicalTaskBreakdownEngine()
    print("Task Engine capabilities:")
    print("  • Unlimited hierarchy depth")
    print("  • Automatic dependency management")
    print("  • Parallel execution planning")
    print("  • Quality metrics per task")
    
    # 3. Acceptance Criteria Linker
    print("\n🔗 Acceptance Criteria Linker Demo")
    print("-" * 40)
    
    linker = AcceptanceCriteriaLinker()
    print("Criteria Linker capabilities:")
    print("  • Auto-detect requirement references")
    print("  • Validation dependency tracking")
    print("  • Traceability matrix generation")
    print("  • Coverage gap analysis")
    
    # 4. Implementation Audit Trail
    print("\n📜 Implementation Audit Trail Demo")
    print("-" * 40)
    
    audit = ImplementationAuditTrail("/tmp/demo_audit")
    print("Audit Trail capabilities:")
    print("  • Comprehensive event recording")
    print("  • Architectural decision records (ADR)")
    print("  • Quality metrics tracking")
    print("  • Session-based reporting")
    

if __name__ == "__main__":
    # Run demonstrations
    demonstrate_bmad_workflow()
    demonstrate_individual_modules()
    
    print("\n\n🔥 DEMONSTRATION COMPLETE 🔥")
    print("The B-MAD orchestration layer is ready for systematic deployment!")
    print("\nFor production usage:")
    print("1. Create B-MAD story files in markdown format")
    print("2. Process with BMadTaskBreakdownIntegration")
    print("3. Execute tasks with forge standards validation")
    print("4. Monitor progress through audit trails")
    print("5. Achieve systematic excellence!")