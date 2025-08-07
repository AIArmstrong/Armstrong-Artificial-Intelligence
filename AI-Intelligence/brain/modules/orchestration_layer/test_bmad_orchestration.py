#!/usr/bin/env python3
"""
Comprehensive Test Suite for BMAD Orchestration Layer
=====================================================

This test script validates all BMAD orchestration modules including:
- story_file_integration.py
- hierarchical_task_breakdown_engine.py
- acceptance_criteria_linker.py
- implementation_audit_trail.py
- bmad_task_breakdown_integration.py

Following Hephaestus Forge Standards with systematic testing excellence.
"""

import sys
import json
import yaml
import traceback
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Tuple
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Test result tracking
class TestResult:
    def __init__(self):
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        self.module_results = {}
        self.performance_metrics = {}
        
    def add_result(self, module: str, test_name: str, passed: bool, 
                   message: str = "", execution_time: float = 0.0):
        """Record test result"""
        self.total_tests += 1
        if passed:
            self.passed_tests += 1
        else:
            self.failed_tests += 1
            
        if module not in self.module_results:
            self.module_results[module] = []
            
        self.module_results[module].append({
            "test": test_name,
            "passed": passed,
            "message": message,
            "execution_time": execution_time
        })
        
    def get_summary(self) -> str:
        """Generate test summary"""
        success_rate = (self.passed_tests / self.total_tests * 100) if self.total_tests > 0 else 0
        
        summary = f"""
🔥 BMAD ORCHESTRATION TEST RESULTS 🔥
=====================================
Total Tests: {self.total_tests}
Passed: {self.passed_tests} ✅
Failed: {self.failed_tests} ❌
Success Rate: {success_rate:.1f}%

Module Results:
"""
        for module, results in self.module_results.items():
            module_passed = sum(1 for r in results if r["passed"])
            module_total = len(results)
            summary += f"\n{module}: {module_passed}/{module_total} passed"
            
            # Show failed tests
            failed = [r for r in results if not r["passed"]]
            if failed:
                summary += f" (Failed: {', '.join(r['test'] for r in failed)})"
                
        return summary

# Initialize test results
test_results = TestResult()

def test_module_import(module_name: str, module_path: str) -> Tuple[bool, Any]:
    """Test if module can be imported"""
    test_name = f"import_{module_name}"
    start_time = datetime.now()
    
    try:
        # Add parent directory to path
        parent_dir = Path(__file__).parent
        if str(parent_dir) not in sys.path:
            sys.path.insert(0, str(parent_dir))
            
        # Import module
        if module_name == "story_file_integration":
            from story_file_integration import StoryFileManager, AAIStoryFile, StoryStatus
            module = sys.modules["story_file_integration"]
        elif module_name == "hierarchical_task_breakdown_engine":
            from hierarchical_task_breakdown_engine import HierarchicalTaskBreakdownEngine, HierarchicalTask
            module = sys.modules["hierarchical_task_breakdown_engine"]
        elif module_name == "acceptance_criteria_linker":
            from acceptance_criteria_linker import AcceptanceCriteriaLinker, RequirementLink
            module = sys.modules["acceptance_criteria_linker"]
        elif module_name == "implementation_audit_trail":
            from implementation_audit_trail import ImplementationAuditTrail, AuditEvent
            module = sys.modules["implementation_audit_trail"]
        elif module_name == "bmad_task_breakdown_integration":
            from bmad_task_breakdown_integration import BMadTaskBreakdownIntegration
            module = sys.modules["bmad_task_breakdown_integration"]
        else:
            raise ValueError(f"Unknown module: {module_name}")
            
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Successfully imported in {execution_time:.2f}s", 
                               execution_time)
        logger.info(f"✅ {module_name} imported successfully")
        return True, module
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        error_msg = f"Import failed: {str(e)}\n{traceback.format_exc()}"
        test_results.add_result(module_name, test_name, False, error_msg, execution_time)
        logger.error(f"❌ {module_name} import failed: {e}")
        return False, None

def test_story_file_integration():
    """Test story file integration module"""
    module_name = "story_file_integration"
    logger.info(f"\n{'='*60}")
    logger.info(f"Testing {module_name}")
    logger.info(f"{'='*60}")
    
    # Test import
    success, module = test_module_import(module_name, "story_file_integration.py")
    if not success:
        return
        
    # Test story creation
    test_name = "story_creation"
    start_time = datetime.now()
    try:
        from story_file_integration import StoryFileManager, AAIStoryFile, StoryStatus
        
        # Create temporary directory for stories
        test_dir = Path("/tmp/test_stories")
        test_dir.mkdir(exist_ok=True)
        
        manager = StoryFileManager(str(test_dir))
        
        story_data = {
            "epic": "TEST-EPIC",
            "title": "Test Story Creation",
            "overview": {
                "as_a": "Test User",
                "i_want": "to validate story creation",
                "so_that": "the system works correctly"
            },
            "functional_requirements": [
                {
                    "id": "REQ-TEST-001",
                    "description": "Test requirement",
                    "acceptance_criteria": ["Criterion 1", "Criterion 2"]
                }
            ]
        }
        
        story = manager.create_story(story_data)
        
        # Validate story
        assert story.story_id.startswith("AAI-STORY-")
        assert story.epic == "TEST-EPIC"
        assert story.status == StoryStatus.DRAFT
        assert story.forge_compliance_score > 0
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Story created: {story.story_id}", execution_time)
        logger.info(f"✅ Story creation test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Story creation test failed: {e}")
        
    # Test forge compliance calculation
    test_name = "forge_compliance"
    start_time = datetime.now()
    try:
        # Test compliance calculation
        story = AAIStoryFile(
            story_id="AAI-STORY-20250805-TEST-001",
            epic="TEST",
            title="Compliance Test"
        )
        
        initial_score = story.calculate_forge_compliance()
        assert 0 <= initial_score <= 1
        
        # Add requirements with acceptance criteria
        story.functional_requirements = [{
            "id": "REQ-001",
            "acceptance_criteria": ["Test criterion"]
        }]
        
        updated_score = story.calculate_forge_compliance()
        assert updated_score > initial_score
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Compliance score: {updated_score:.2%}", execution_time)
        logger.info(f"✅ Forge compliance test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Forge compliance test failed: {e}")

def test_hierarchical_task_breakdown():
    """Test hierarchical task breakdown engine"""
    module_name = "hierarchical_task_breakdown_engine"
    logger.info(f"\n{'='*60}")
    logger.info(f"Testing {module_name}")
    logger.info(f"{'='*60}")
    
    # Test import
    success, module = test_module_import(module_name, "hierarchical_task_breakdown_engine.py")
    if not success:
        return
        
    # Test task decomposition
    test_name = "task_decomposition"
    start_time = datetime.now()
    try:
        from hierarchical_task_breakdown_engine import HierarchicalTaskBreakdownEngine
        
        engine = HierarchicalTaskBreakdownEngine()
        
        # Test story
        story = {
            "story_id": "AAI-STORY-TEST-001",
            "title": "Test Hierarchical Decomposition",
            "story_overview": {
                "as_a": "Developer",
                "i_want": "hierarchical tasks",
                "so_that": "work is organized"
            },
            "functional_requirements": [
                {
                    "id": "REQ-001",
                    "description": "Support hierarchies",
                    "acceptance_criteria": ["Unlimited depth", "Parent-child links"]
                }
            ],
            "task_breakdown": {
                "Foundation": [
                    {
                        "id": "TASK-001",
                        "description": "Setup infrastructure",
                        "estimated_hours": 4
                    }
                ],
                "Implementation": [
                    {
                        "id": "TASK-002",
                        "description": "Build core features",
                        "estimated_hours": 8,
                        "subtasks": [
                            {"id": "TASK-002-1", "description": "Feature A"},
                            {"id": "TASK-002-2", "description": "Feature B"}
                        ]
                    }
                ]
            }
        }
        
        tasks = engine.decompose_story(story)
        
        # Validate decomposition
        assert len(tasks) > 0
        assert any(t.level == 0 for t in tasks)  # Has root task
        assert any(t.level > 0 for t in tasks)   # Has subtasks
        assert any(t.parent_id is not None for t in tasks)  # Has parent-child relationships
        
        # Check hierarchy depth
        max_depth = max(t.level for t in tasks)
        assert max_depth >= 2
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Created {len(tasks)} tasks, max depth: {max_depth}", 
                               execution_time)
        logger.info(f"✅ Task decomposition test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Task decomposition test failed: {e}")
        
    # Test execution plan generation
    test_name = "execution_plan"
    start_time = datetime.now()
    try:
        # Generate execution plan
        waves = engine.generate_execution_plan("AAI-STORY-TEST-001")
        
        assert len(waves) > 0
        assert all(len(wave) > 0 for wave in waves)
        
        # Verify no task appears in multiple waves
        all_task_ids = []
        for wave in waves:
            for task in wave:
                assert task.id not in all_task_ids
                all_task_ids.append(task.id)
                
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Generated {len(waves)} execution waves", execution_time)
        logger.info(f"✅ Execution plan test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Execution plan test failed: {e}")

def test_acceptance_criteria_linker():
    """Test acceptance criteria linking system"""
    module_name = "acceptance_criteria_linker"
    logger.info(f"\n{'='*60}")
    logger.info(f"Testing {module_name}")
    logger.info(f"{'='*60}")
    
    # Test import
    success, module = test_module_import(module_name, "acceptance_criteria_linker.py")
    if not success:
        return
        
    # Test requirement analysis
    test_name = "requirement_analysis"
    start_time = datetime.now()
    try:
        from acceptance_criteria_linker import AcceptanceCriteriaLinker, LinkType
        
        linker = AcceptanceCriteriaLinker()
        
        story = {
            "story_id": "AAI-STORY-TEST-001",
            "functional_requirements": [
                {
                    "id": "REQ-001",
                    "description": "User authentication",
                    "acceptance_criteria": ["Users can login", "Passwords are encrypted"]
                },
                {
                    "id": "REQ-002",
                    "description": "Data validation",
                    "acceptance_criteria": ["Input is sanitized", "Errors are handled"]
                }
            ]
        }
        
        coverage = linker.analyze_story_requirements(story)
        
        assert len(coverage) == 2
        assert "REQ-001" in coverage
        assert coverage["REQ-001"].total_criteria == 2
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Analyzed {len(coverage)} requirements", execution_time)
        logger.info(f"✅ Requirement analysis test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Requirement analysis test failed: {e}")
        
    # Test criterion linking
    test_name = "criterion_linking"
    start_time = datetime.now()
    try:
        # Create and link criteria
        trace = linker.create_criterion_trace(
            "TASK-001-AC-1",
            "[REQ-001] Users can login successfully",
            "TASK-001"
        )
        
        # Should auto-detect REQ-001
        assert "REQ-001" in trace.linked_requirements
        
        # Manual link
        link = linker.link_criterion_to_requirement(
            "TASK-001-AC-1",
            "TASK-001",
            "REQ-001",
            LinkType.IMPLEMENTS
        )
        
        assert link.requirement_id == "REQ-001"
        assert link.link_type == LinkType.IMPLEMENTS
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               "Criterion linking successful", execution_time)
        logger.info(f"✅ Criterion linking test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Criterion linking test failed: {e}")

def test_implementation_audit_trail():
    """Test implementation audit trail system"""
    module_name = "implementation_audit_trail"
    logger.info(f"\n{'='*60}")
    logger.info(f"Testing {module_name}")
    logger.info(f"{'='*60}")
    
    # Test import
    success, module = test_module_import(module_name, "implementation_audit_trail.py")
    if not success:
        return
        
    # Test event recording
    test_name = "event_recording"
    start_time = datetime.now()
    try:
        from implementation_audit_trail import ImplementationAuditTrail, AuditEventType, AuditImpact
        
        # Use temp directory for audit trails
        audit_trail = ImplementationAuditTrail("/tmp/test_audit_trails")
        
        # Record various events
        event1 = audit_trail.record_event(
            AuditEventType.STORY_CREATED,
            "Test story created",
            impact=AuditImpact.HIGH,
            story_id="TEST-001"
        )
        
        event2 = audit_trail.record_event(
            AuditEventType.TASK_STARTED,
            "Test task started",
            task_id="TASK-001",
            parent_event=event1.event_id
        )
        
        assert event1.event_id != event2.event_id
        assert event2.parent_event_id == event1.event_id
        assert len(audit_trail.events) >= 2
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Recorded {len(audit_trail.events)} events", execution_time)
        logger.info(f"✅ Event recording test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Event recording test failed: {e}")
        
    # Test decision recording
    test_name = "decision_recording"
    start_time = datetime.now()
    try:
        decision = audit_trail.record_decision(
            title="Use hierarchical task model",
            context="Need to support complex work breakdown",
            decision="Implement recursive task structure",
            rationale="Enables natural representation of work",
            confidence=0.90
        )
        
        assert decision.decision_id.startswith("ADR-")
        assert decision.confidence_score == 0.90
        assert decision.status == "proposed"
        
        # Check markdown generation
        markdown = decision.to_markdown()
        assert "# ADR-" in markdown
        assert "hierarchical task model" in markdown
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Decision recorded: {decision.decision_id}", execution_time)
        logger.info(f"✅ Decision recording test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Decision recording test failed: {e}")

def test_bmad_integration():
    """Test complete BMAD integration module"""
    module_name = "bmad_task_breakdown_integration"
    logger.info(f"\n{'='*60}")
    logger.info(f"Testing {module_name}")
    logger.info(f"{'='*60}")
    
    # Test import
    success, module = test_module_import(module_name, "bmad_task_breakdown_integration.py")
    if not success:
        return
        
    # Test integrated processing
    test_name = "integrated_processing"
    start_time = datetime.now()
    try:
        from bmad_task_breakdown_integration import BMadTaskBreakdownIntegration
        
        # Initialize integration
        integration = BMadTaskBreakdownIntegration(
            ctr_path="/tmp/test_ctr.md",
            audit_path="/tmp/test_audit"
        )
        
        # Create test story file
        import tempfile
        story_content = """---
story_id: AAI-STORY-TEST-INTEGRATION-001
title: Integration Test Story
epic: TEST
---

# Integration Test Story

## Story Overview
**AS A** Test System
**I WANT** to validate BMAD integration
**SO THAT** all components work together
"""
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write(story_content)
            story_path = f.name
            
        # Process story
        result = integration.process_bmad_story(story_path)
        
        # Validate results
        assert result["story_id"] == "AAI-STORY-TEST-INTEGRATION-001"
        assert "task_breakdown" in result
        assert "requirements_traceability" in result
        assert "quality_validation" in result
        assert "forge_metrics" in result
        
        # Clean up
        import os
        os.unlink(story_path)
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               f"Processed story with {result['task_breakdown']['total_tasks']} tasks", 
                               execution_time)
        logger.info(f"✅ Integrated processing test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Integrated processing test failed: {e}")
        
    # Test quality gates
    test_name = "quality_gates"
    start_time = datetime.now()
    try:
        from bmad_task_breakdown_integration import QualityGate
        
        gate = QualityGate(
            name="test_coverage",
            description="Test coverage must be high",
            threshold=0.80,
            metric_name="test_coverage"
        )
        
        # Test passing gate
        metrics = {"test_coverage": 0.85}
        passed, message = gate.evaluate(metrics)
        assert passed
        assert "≥" in message
        
        # Test failing gate
        metrics = {"test_coverage": 0.75}
        passed, message = gate.evaluate(metrics)
        assert not passed
        assert "<" in message
        
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, True, 
                               "Quality gates working correctly", execution_time)
        logger.info(f"✅ Quality gates test passed")
        
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result(module_name, test_name, False, str(e), execution_time)
        logger.error(f"❌ Quality gates test failed: {e}")

def run_performance_tests():
    """Run performance benchmarks"""
    logger.info(f"\n{'='*60}")
    logger.info("Running Performance Tests")
    logger.info(f"{'='*60}")
    
    test_name = "large_story_processing"
    start_time = datetime.now()
    
    try:
        from bmad_task_breakdown_integration import BMadTaskBreakdownIntegration
        
        # Create a large story with many requirements and tasks
        large_story = {
            "story_id": "AAI-STORY-PERF-001",
            "title": "Performance Test Story",
            "functional_requirements": []
        }
        
        # Add 50 requirements with 5 criteria each
        for i in range(50):
            req = {
                "id": f"REQ-{i:03d}",
                "description": f"Requirement {i}",
                "acceptance_criteria": [f"Criterion {j}" for j in range(5)]
            }
            large_story["functional_requirements"].append(req)
            
        # Process and measure time
        integration = BMadTaskBreakdownIntegration()
        
        # Analyze requirements
        from acceptance_criteria_linker import AcceptanceCriteriaLinker
        linker = AcceptanceCriteriaLinker()
        coverage = linker.analyze_story_requirements(large_story)
        
        # Decompose tasks
        from hierarchical_task_breakdown_engine import HierarchicalTaskBreakdownEngine
        engine = HierarchicalTaskBreakdownEngine()
        tasks = engine.decompose_story(large_story)
        
        execution_time = (datetime.now() - start_time).total_seconds()
        
        # Performance criteria: Should process in under 5 seconds
        passed = execution_time < 5.0
        
        test_results.add_result("performance", test_name, passed,
                               f"Processed {len(large_story['functional_requirements'])} requirements in {execution_time:.2f}s",
                               execution_time)
        
        if passed:
            logger.info(f"✅ Performance test passed: {execution_time:.2f}s < 5.0s")
        else:
            logger.warning(f"⚠️ Performance test slow: {execution_time:.2f}s > 5.0s")
            
    except Exception as e:
        execution_time = (datetime.now() - start_time).total_seconds()
        test_results.add_result("performance", test_name, False, str(e), execution_time)
        logger.error(f"❌ Performance test failed: {e}")

def main():
    """Run all tests"""
    logger.info("🔥 STARTING BMAD ORCHESTRATION LAYER TESTS 🔥")
    logger.info(f"Testing at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test each module
    test_story_file_integration()
    test_hierarchical_task_breakdown()
    test_acceptance_criteria_linker()
    test_implementation_audit_trail()
    test_bmad_integration()
    
    # Run performance tests
    run_performance_tests()
    
    # Generate summary
    summary = test_results.get_summary()
    print(summary)
    
    # Save detailed results
    results_file = Path("/tmp/bmad_test_results.json")
    with open(results_file, 'w') as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total": test_results.total_tests,
                "passed": test_results.passed_tests,
                "failed": test_results.failed_tests,
                "success_rate": (test_results.passed_tests / test_results.total_tests * 100) if test_results.total_tests > 0 else 0
            },
            "modules": test_results.module_results
        }, f, indent=2)
    
    logger.info(f"\nDetailed results saved to: {results_file}")
    
    # Return exit code based on results
    return 0 if test_results.failed_tests == 0 else 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)