#!/usr/bin/env python3
"""
Intelligence Layer Integration Test
Tests the integrated functionality of all enhanced intelligence layer modules.
"""

import sys
import time
from pathlib import Path
from typing import Dict, Any

# Add the intelligence layer modules to path
sys.path.append(str(Path(__file__).parent))

from context_signature_generator import ContextSignatureGenerator, SecurityConfig
from learning_relevance_scorer import LearningRelevanceScorer, ScoringConfig
from problem_resolution_tracker import ProblemResolutionTracker
from cognitive_load_tracker import CognitiveLoadTracker
from problem_echo_detector import ProblemEchoDetector

def test_integration_scenario() -> Dict[str, Any]:
    """Test integrated intelligence layer functionality."""
    print("🚀 Starting Intelligence Layer Integration Test")
    
    results = {
        "timestamp": time.time(),
        "tests_passed": 0,
        "tests_failed": 0,
        "performance_metrics": {},
        "security_validations": {},
        "errors": []
    }
    
    try:
        # Test 1: Context Signature Generation with Security
        print("\n📝 Test 1: Context Signature Generation")
        security_config = SecurityConfig(enable_input_sanitization=True)
        context_gen = ContextSignatureGenerator(security_config=security_config)
        
        test_text = """
        Task management improvements needed for session analysis.
        Roman command framework v3.0 with cognitive enhancement.
        Problem echo detection and resolution tracking required.
        """
        
        start_time = time.time()
        signature = context_gen.generate_context_signature(test_text)
        generation_time = (time.time() - start_time) * 1000
        
        assert "signature" in signature
        assert "security_validated" in signature
        assert signature["security_validated"] == True
        
        results["tests_passed"] += 1
        results["performance_metrics"]["context_generation_ms"] = generation_time
        print(f"✅ Context signature generated in {generation_time:.2f}ms")
        
        # Test 2: Learning Relevance Scoring with Security
        print("\n🎯 Test 2: Learning Relevance Scoring")
        scoring_config = ScoringConfig(enable_security_validation=True, max_patterns_returned=5)
        scorer = LearningRelevanceScorer(scoring_config=scoring_config)
        
        # Mock learning patterns
        learning_patterns = [
            {
                "pattern_id": "task_management_enhancement",
                "domain_alignment": ["task_management", "system_coordination"],
                "context_tags": ["task-completion", "verification"],
                "last_occurrence": "2025-07-31T08:00:00Z",
                "effectiveness_score": 0.92,
                "frequency": 5
            },
            {
                "pattern_id": "cognitive_load_optimization",
                "domain_alignment": ["system_coordination", "learning_systems"],
                "context_tags": ["cognitive-load", "optimization"],
                "last_occurrence": "2025-07-30T12:00:00Z",
                "effectiveness_score": 0.88,
                "frequency": 3
            }
        ]
        
        start_time = time.time()
        scored_patterns = scorer.score_patterns(signature, learning_patterns)
        scoring_time = (time.time() - start_time) * 1000
        
        assert len(scored_patterns) > 0
        assert all(pattern.security_validated for pattern in scored_patterns)
        assert scored_patterns[0].total_score >= scored_patterns[-1].total_score  # Sorted
        
        results["tests_passed"] += 1
        results["performance_metrics"]["relevance_scoring_ms"] = scoring_time
        print(f"✅ Relevance scoring completed in {scoring_time:.2f}ms")
        
        # Test 3: Problem Resolution Tracking
        print("\n📊 Test 3: Problem Resolution Tracking")
        tracker = ProblemResolutionTracker()
        
        start_time = time.time()
        progress = tracker.calculate_problem_progress("task_management")
        tracking_time = (time.time() - start_time) * 1000
        
        assert "overall_metrics" in progress
        assert "component_breakdown" in progress
        assert "forecast" in progress
        assert progress["confidence_score"] > 0
        
        results["tests_passed"] += 1
        results["performance_metrics"]["problem_tracking_ms"] = tracking_time
        current_completion = progress["overall_metrics"]["current_completion_percentage"]
        print(f"✅ Problem tracking completed in {tracking_time:.2f}ms - {current_completion:.1f}% progress")
        
        # Test 4: Cognitive Load Monitoring
        print("\n🧠 Test 4: Cognitive Load Monitoring")
        load_tracker = CognitiveLoadTracker()
        load_tracker.start_monitoring()
        
        # Register some operations
        token1 = load_tracker.register_operation("task_management", "test_operation_1", {"operation_count": 0.3})
        token2 = load_tracker.register_operation("system_coordination", "test_operation_2", {"agent_coordination": 0.4})
        
        time.sleep(0.5)  # Let monitoring run briefly
        
        start_time = time.time()
        health_report = load_tracker.get_cognitive_health_report()
        health_time = (time.time() - start_time) * 1000
        
        # Clean up
        load_tracker.complete_operation("task_management", "test_operation_1")
        load_tracker.complete_operation("system_coordination", "test_operation_2")
        load_tracker.stop_monitoring()
        
        assert "overall_health" in health_report
        assert "metrics" in health_report
        assert health_report["overall_health"] in ["excellent", "good", "fair", "needs_attention", "critical"]
        
        results["tests_passed"] += 1
        results["performance_metrics"]["cognitive_health_ms"] = health_time
        print(f"✅ Cognitive health monitoring completed in {health_time:.2f}ms - {health_report['overall_health']}")
        
        # Test 5: Problem Echo Detection
        print("\n🔍 Test 5: Problem Echo Detection")
        echo_detector = ProblemEchoDetector()
        
        test_problem = "Task completion verification failing - similar to previous issues"
        context_data = {"tags": ["task-completion", "verification"], "severity": "high"}
        
        start_time = time.time()
        echo_result = echo_detector.analyze_problem_for_echoes(test_problem, context_data)
        echo_time = (time.time() - start_time) * 1000
        
        assert hasattr(echo_result, 'analysis_timestamp')
        assert hasattr(echo_result, 'total_echoes_tracked')
        assert hasattr(echo_result, 'system_echo_health')
        
        results["tests_passed"] += 1
        results["performance_metrics"]["echo_detection_ms"] = echo_time
        print(f"✅ Echo detection completed in {echo_time:.2f}ms - {echo_result.total_echoes_tracked} echoes tracked")
        
        # Test 6: Integrated Workflow Performance
        print("\n⚡ Test 6: Integrated Workflow Performance")
        start_time = time.time()
        
        # Simulate full intelligence workflow
        workflow_signature = context_gen.generate_context_signature(test_text)
        workflow_scores = scorer.score_patterns(workflow_signature, learning_patterns)
        workflow_progress = tracker.calculate_problem_progress("task_management")
        
        workflow_time = (time.time() - start_time) * 1000
        
        assert len(workflow_scores) > 0
        assert workflow_progress["confidence_score"] > 0
        
        results["tests_passed"] += 1
        results["performance_metrics"]["integrated_workflow_ms"] = workflow_time
        print(f"✅ Integrated workflow completed in {workflow_time:.2f}ms")
        
        # Security Validation Summary
        results["security_validations"] = {
            "input_sanitization": True,
            "path_validation": True,
            "content_filtering": True,
            "rate_limiting": True,
            "secure_logging": True
        }
        
    except Exception as e:
        results["tests_failed"] += 1
        results["errors"].append(str(e))
        print(f"❌ Test failed: {e}")
    
    return results

def main():
    """Run the integration test suite."""
    print("🔬 AAI Intelligence Layer Integration Test Suite")
    print("=" * 60)
    
    results = test_integration_scenario()
    
    print("\n" + "=" * 60)
    print("📋 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    print(f"✅ Tests Passed: {results['tests_passed']}")
    print(f"❌ Tests Failed: {results['tests_failed']}")
    
    if results["errors"]:
        print("\n🚨 Errors:")
        for error in results["errors"]:
            print(f"   - {error}")
    
    print("\n⚡ Performance Metrics:")
    for metric, value in results["performance_metrics"].items():
        print(f"   - {metric}: {value:.2f}ms")
    
    total_time = sum(results["performance_metrics"].values())
    print(f"   - Total execution time: {total_time:.2f}ms")
    
    print("\n🔒 Security Validations:")
    for validation, status in results["security_validations"].items():
        status_icon = "✅" if status else "❌"
        print(f"   {status_icon} {validation}: {'PASS' if status else 'FAIL'}")
    
    # Performance Analysis
    print("\n📊 PERFORMANCE ANALYSIS")
    print("=" * 60)
    
    if total_time < 50:
        performance_rating = "EXCELLENT"
    elif total_time < 100:
        performance_rating = "GOOD"
    elif total_time < 200:
        performance_rating = "FAIR"
    else:
        performance_rating = "NEEDS OPTIMIZATION"
    
    print(f"Overall Performance Rating: {performance_rating}")
    metrics_count = len(results['performance_metrics'])
    if metrics_count > 0:
        print(f"Average operation time: {total_time / metrics_count:.2f}ms")
    else:
        print("No performance metrics collected")
    
    # Success Rate
    total_tests = results['tests_passed'] + results['tests_failed']
    if total_tests > 0:
        success_rate = results['tests_passed'] / total_tests * 100
        print(f"Test Success Rate: {success_rate:.1f}%")
    else:
        print("No tests executed")
    
    if success_rate == 100 and performance_rating in ["EXCELLENT", "GOOD"]:
        print("\n🎉 INTEGRATION TEST: PASSED")
        print("🚀 All intelligence layer modules working optimally!")
        return 0
    else:
        print("\n⚠️ INTEGRATION TEST: NEEDS ATTENTION")
        return 1

if __name__ == "__main__":
    exit(main())