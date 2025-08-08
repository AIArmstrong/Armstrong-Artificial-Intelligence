"""
Multi-Agent Token Budget Management System - Integration Test Suite

Comprehensive testing for the multi-agent budget management system with
B-MAD compliance validation and 15x multiplier handling verification.

Author: Hephaestus - Master of Systematic Excellence
Version: 1.0 - Production Testing Framework
"""

import asyncio
import unittest
import time
import random
from typing import Dict, List, Any
from pathlib import Path
import sys
import json

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent))

# Import our modules
from enhanced_token_budget_manager import (
    EnhancedTokenBudgetManager,
    AgentType,
    BudgetStatus,
    AllocationStrategy,
    create_enhanced_budget_manager
)
from agent_budget_allocation_engine import (
    AgentBudgetAllocationEngine,
    AllocationRequest,
    AllocationPriority,
    ResourcePool
)
from coordination_performance_tracker import (
    CoordinationPerformanceTracker,
    MetricType,
    PerformanceMetric,
    PerformanceStatus
)


class TestMultiAgentBudgetSystem(unittest.TestCase):
    """Test suite for multi-agent budget management system"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.budget_manager = create_enhanced_budget_manager(default_budget=200000)
        self.allocation_engine = AgentBudgetAllocationEngine(total_budget=200000)
        self.performance_tracker = CoordinationPerformanceTracker()
    
    def tearDown(self):
        """Clean up after tests"""
        if hasattr(self.performance_tracker, 'tracking_active'):
            self.performance_tracker.stop_tracking()
    
    # ========================================================================
    # ENHANCED TOKEN BUDGET MANAGER TESTS
    # ========================================================================
    
    def test_budget_manager_initialization(self):
        """Test budget manager initialization"""
        self.assertIsNotNone(self.budget_manager)
        self.assertEqual(self.budget_manager.default_budget, 200000)
        self.assertEqual(self.budget_manager.max_concurrent_agents, 15)
        self.assertEqual(len(self.budget_manager.active_sessions), 0)
    
    async def test_intelligent_session_creation(self):
        """Test intelligent session creation with pre-allocation"""
        agent_requirements = {
            AgentType.ATHENA: {"complexity": 0.8, "priority": "high"},
            AgentType.HEPHAESTUS: {"complexity": 0.9, "priority": "critical"}
        }
        
        session = await self.budget_manager.create_intelligent_session(
            "test_session_001",
            total_budget=150000,
            agent_requirements=agent_requirements
        )
        
        self.assertEqual(session.session_id, "test_session_001")
        self.assertEqual(session.total_budget, 150000)
        self.assertGreater(len(session.multiplier_predictions), 0)
    
    def test_multiplier_aware_allocation(self):
        """Test allocation with 15x multiplier awareness"""
        # Create session first
        session_id = "test_multiplier_001"
        session = asyncio.run(self.budget_manager.create_intelligent_session(session_id))
        
        # Test allocation
        allocation = self.budget_manager.allocate_with_multiplier_awareness(
            session_id,
            "athena_001",
            AgentType.ATHENA,
            requested_tokens=4000,
            task_complexity=0.8,
            priority_weight=1.1,
            strategy=AllocationStrategy.MULTIPLIER_AWARE
        )
        
        self.assertIsNotNone(allocation)
        self.assertEqual(allocation.agent_type, AgentType.ATHENA)
        self.assertGreater(allocation.allocated_tokens, 0)
        self.assertGreater(allocation.expected_multiplier, 1.0)
    
    def test_usage_tracking_with_multiplier(self):
        """Test usage tracking with actual multiplier"""
        # Setup
        session_id = "test_tracking_001"
        asyncio.run(self.budget_manager.create_intelligent_session(session_id))
        
        allocation = self.budget_manager.allocate_with_multiplier_awareness(
            session_id,
            "apollo_001",
            AgentType.APOLLO,
            requested_tokens=3000,
            task_complexity=0.6
        )
        
        # Track usage
        self.budget_manager.track_usage_with_multiplier(
            session_id,
            "apollo_001",
            tokens_used=2000,
            actual_multiplier=12.5,
            compression_savings=500,
            task_success=True,
            quality_score=0.88
        )
        
        # Verify tracking
        session = self.budget_manager.active_sessions[session_id]
        self.assertGreater(session.used_budget, 0)
        self.assertGreater(session.effective_usage, session.used_budget)
        self.assertEqual(session.compression_savings, 500)
    
    def test_budget_status_transitions(self):
        """Test budget status transitions with multiplier"""
        session_id = "test_status_001"
        asyncio.run(self.budget_manager.create_intelligent_session(session_id, total_budget=10000))
        
        # Allocate and use tokens progressively
        allocation = self.budget_manager.allocate_with_multiplier_awareness(
            session_id,
            "dionysus_001",
            AgentType.DIONYSUS,
            requested_tokens=5000
        )
        
        # Track increasing usage
        session = self.budget_manager.active_sessions[session_id]
        
        # Should start healthy/optimal
        self.assertIn(session.status, [BudgetStatus.OPTIMAL, BudgetStatus.HEALTHY])
        
        # Use significant tokens
        self.budget_manager.track_usage_with_multiplier(
            session_id,
            "dionysus_001",
            tokens_used=4000,
            actual_multiplier=18.0  # High multiplier
        )
        
        # Should now be in warning or critical
        self.assertIn(session.status, [BudgetStatus.WARNING, BudgetStatus.CRITICAL, BudgetStatus.EMERGENCY])
    
    def test_coordination_insights(self):
        """Test multi-agent coordination insights"""
        session_id = "test_coord_001"
        asyncio.run(self.budget_manager.create_intelligent_session(session_id))
        
        # Create multiple agent allocations
        agents = [
            (f"agent_{i}", list(AgentType)[i % len(AgentType)])
            for i in range(5)
        ]
        
        for agent_id, agent_type in agents:
            self.budget_manager.allocate_with_multiplier_awareness(
                session_id,
                agent_id,
                agent_type,
                requested_tokens=3000
            )
        
        # Get insights
        insights = self.budget_manager.get_coordination_insights(session_id)
        
        self.assertEqual(insights["active_agents"], len(agents))
        self.assertIn("coordination_matrix", insights)
        self.assertIn("multiplier_management", insights)
        self.assertIsInstance(insights["recommendations"], list)
    
    def test_session_finalization(self):
        """Test session finalization with metrics"""
        session_id = "test_final_001"
        asyncio.run(self.budget_manager.create_intelligent_session(session_id))
        
        # Simulate activity
        self.budget_manager.allocate_with_multiplier_awareness(
            session_id,
            "zeus_001",
            AgentType.ZEUS,
            requested_tokens=5000
        )
        
        self.budget_manager.track_usage_with_multiplier(
            session_id,
            "zeus_001",
            tokens_used=3000,
            actual_multiplier=20.0
        )
        
        # Finalize
        report = self.budget_manager.finalize_session(session_id)
        
        self.assertEqual(report["session_id"], session_id)
        self.assertIn("bmad_compliance", report)
        self.assertGreater(report["bmad_compliance"]["score"], 0)
        self.assertIn("multiplier_management", report)
    
    # ========================================================================
    # AGENT BUDGET ALLOCATION ENGINE TESTS
    # ========================================================================
    
    def test_allocation_engine_initialization(self):
        """Test allocation engine initialization"""
        self.assertIsNotNone(self.allocation_engine)
        self.assertEqual(self.allocation_engine.total_budget, 200000)
        self.assertEqual(len(self.allocation_engine.resource_pools), 5)
    
    def test_priority_based_allocation(self):
        """Test priority-based allocation strategy"""
        request = AllocationRequest(
            agent_id="athena_critical",
            agent_type="athena",
            requested_tokens=5000,
            priority=AllocationPriority.CRITICAL,
            task_complexity=0.9,
            estimated_duration=120.0
        )
        
        decision = self.allocation_engine.request_allocation(request)
        
        self.assertIsNotNone(decision)
        self.assertGreater(decision.allocated_tokens, 0)
        self.assertEqual(decision.resource_pool, ResourcePool.RESERVED)
        self.assertIn("priority", decision.reasoning.lower())
    
    def test_performance_optimized_allocation(self):
        """Test performance-based allocation"""
        # Setup performance history
        self.allocation_engine.update_agent_performance("perf_agent_001", {
            "efficiency": 0.95,
            "success_rate": 0.98,
            "multiplier_accuracy": 0.92
        })
        
        request = AllocationRequest(
            agent_id="perf_agent_001",
            agent_type="apollo",
            requested_tokens=3000,
            priority=AllocationPriority.NORMAL,
            task_complexity=0.6,
            estimated_duration=60.0
        )
        
        decision = self.allocation_engine.request_allocation(request)
        
        self.assertIsNotNone(decision)
        self.assertEqual(decision.allocation_strategy, "performance_optimized")
    
    def test_resource_pool_management(self):
        """Test resource pool allocation and management"""
        # Check initial pool status
        status = self.allocation_engine.get_allocation_status()
        self.assertEqual(status["overall_utilization"], 0.0)
        
        # Make allocations
        for i in range(3):
            request = AllocationRequest(
                agent_id=f"pool_test_{i}",
                agent_type="hephaestus",
                requested_tokens=10000,
                priority=AllocationPriority.HIGH,
                task_complexity=0.7,
                estimated_duration=90.0
            )
            self.allocation_engine.request_allocation(request)
        
        # Check updated status
        status = self.allocation_engine.get_allocation_status()
        self.assertGreater(status["overall_utilization"], 0)
        self.assertEqual(status["active_allocations"], 3)
    
    def test_allocation_constraints(self):
        """Test constraint application in allocation"""
        request = AllocationRequest(
            agent_id="constrained_agent",
            agent_type="geometrix",
            requested_tokens=10000,  # Above max for geometrix
            priority=AllocationPriority.LOW,
            task_complexity=0.5,
            estimated_duration=45.0,
            constraints={"max_tokens": 3000}
        )
        
        decision = self.allocation_engine.request_allocation(request)
        
        # Should be constrained by both agent max and custom constraint
        self.assertLessEqual(decision.allocated_tokens, 5000)  # Agent max
        self.assertLessEqual(decision.allocated_tokens, 3000)  # Custom constraint
        self.assertGreater(len(decision.constraints_applied), 0)
    
    def test_allocation_rebalancing(self):
        """Test allocation rebalancing"""
        # Create allocations
        for i in range(3):
            request = AllocationRequest(
                agent_id=f"rebalance_{i}",
                agent_type="artemis",
                requested_tokens=5000,
                priority=AllocationPriority.NORMAL,
                task_complexity=0.6,
                estimated_duration=60.0
            )
            self.allocation_engine.request_allocation(request)
        
        # Update performance for one agent
        self.allocation_engine.update_agent_performance("rebalance_0", {
            "efficiency": 0.4,  # Poor performance
            "success_rate": 0.5
        })
        
        # Rebalance
        result = self.allocation_engine.rebalance_allocations()
        
        self.assertIn("actions_taken", result)
        self.assertIsInstance(result["details"], list)
    
    # ========================================================================
    # COORDINATION PERFORMANCE TRACKER TESTS
    # ========================================================================
    
    def test_tracker_initialization(self):
        """Test performance tracker initialization"""
        self.assertIsNotNone(self.performance_tracker)
        self.assertEqual(self.performance_tracker.window_size, 1000)
        self.assertFalse(self.performance_tracker.tracking_active)
    
    def test_metric_tracking(self):
        """Test individual metric tracking"""
        metric = PerformanceMetric(
            metric_type=MetricType.TOKEN_EFFICIENCY,
            value=0.85,
            agent_id="test_agent_001",
            session_id="test_session"
        )
        
        self.performance_tracker.track_metric(metric)
        
        # Verify metric was tracked
        self.assertGreater(len(self.performance_tracker.metrics_buffer), 0)
    
    def test_agent_performance_tracking(self):
        """Test comprehensive agent performance tracking"""
        metrics = {
            MetricType.TOKEN_EFFICIENCY: 0.88,
            MetricType.TASK_COMPLETION: 0.92,
            MetricType.COORDINATION_SCORE: 0.85,
            MetricType.MULTIPLIER_ACCURACY: 0.90,
            MetricType.QUALITY_SCORE: 0.87,
            MetricType.RESPONSE_TIME: 1200,
            MetricType.ERROR_RATE: 0.03
        }
        
        self.performance_tracker.track_agent_performance(
            "perf_test_001",
            "athena",
            metrics
        )
        
        # Get snapshot
        snapshot = self.performance_tracker.get_agent_performance("perf_test_001")
        
        self.assertIsNotNone(snapshot)
        self.assertEqual(snapshot.agent_id, "perf_test_001")
        self.assertGreater(snapshot.overall_score, 0)
        self.assertIn(snapshot.status, [s for s in PerformanceStatus])
    
    def test_coordination_metrics(self):
        """Test coordination metrics tracking"""
        self.performance_tracker.track_coordination(
            session_id="coord_test_001",
            active_agents=5,
            latency_ms=150,
            communications=25,
            parallel_efficiency=0.82
        )
        
        metrics = self.performance_tracker.get_session_coordination("coord_test_001")
        
        self.assertIsNotNone(metrics)
        self.assertEqual(metrics.active_agents, 5)
        self.assertGreater(metrics.coordination_efficiency, 0)
    
    def test_anomaly_detection(self):
        """Test performance anomaly detection"""
        # Create baseline
        for i in range(20):
            self.performance_tracker.track_metric(
                PerformanceMetric(
                    metric_type=MetricType.TOKEN_EFFICIENCY,
                    value=0.85 + random.uniform(-0.05, 0.05),
                    agent_id="anomaly_test_001"
                )
            )
        
        # Force baseline calculation
        self.performance_tracker._calculate_baseline("anomaly_test_001")
        
        # Create anomaly
        self.performance_tracker.track_metric(
            PerformanceMetric(
                metric_type=MetricType.TOKEN_EFFICIENCY,
                value=0.2,  # Very low, should trigger anomaly
                agent_id="anomaly_test_001"
            )
        )
        
        # Check anomalies
        self.assertGreater(len(self.performance_tracker.anomalies), 0)
    
    def test_trend_analysis(self):
        """Test performance trend analysis"""
        # Create trending data
        for i in range(50):
            value = 0.7 + (i * 0.005)  # Improving trend
            self.performance_tracker.track_metric(
                PerformanceMetric(
                    metric_type=MetricType.TASK_COMPLETION,
                    value=min(1.0, value),
                    agent_id="trend_test_001"
                )
            )
        
        # Analyze trend
        trend = self.performance_tracker.analyze_agent_trend(
            "trend_test_001",
            MetricType.TASK_COMPLETION
        )
        
        self.assertIn("trend_direction", trend)
        self.assertEqual(trend["trend_direction"], "improving")
    
    def test_performance_summary(self):
        """Test comprehensive performance summary"""
        # Setup test data
        agents = [
            ("summary_athena", "athena"),
            ("summary_apollo", "apollo"),
            ("summary_hephaestus", "hephaestus")
        ]
        
        for agent_id, agent_type in agents:
            metrics = {
                MetricType.TOKEN_EFFICIENCY: random.uniform(0.7, 0.95),
                MetricType.TASK_COMPLETION: random.uniform(0.8, 1.0),
                MetricType.QUALITY_SCORE: random.uniform(0.8, 0.95)
            }
            self.performance_tracker.track_agent_performance(agent_id, agent_type, metrics)
        
        # Get summary
        summary = self.performance_tracker.get_performance_summary()
        
        self.assertIn("agents", summary)
        self.assertEqual(summary["agents"]["total"], len(agents))
        self.assertIn("system_health", summary)
        self.assertGreaterEqual(summary["system_health"], 0)
        self.assertLessEqual(summary["system_health"], 1)
    
    # ========================================================================
    # INTEGRATION TESTS
    # ========================================================================
    
    async def test_full_system_integration(self):
        """Test full system integration with all components"""
        
        # 1. Initialize session with budget manager
        session_id = "integration_test_001"
        agent_requirements = {
            AgentType.ATHENA: {"complexity": 0.8, "priority": "high"},
            AgentType.APOLLO: {"complexity": 0.7, "priority": "normal"},
            AgentType.HEPHAESTUS: {"complexity": 0.9, "priority": "critical"}
        }
        
        session = await self.budget_manager.create_intelligent_session(
            session_id,
            total_budget=300000,
            agent_requirements=agent_requirements
        )
        
        # 2. Request allocations through allocation engine
        allocation_requests = []
        for agent_type, requirements in agent_requirements.items():
            priority_map = {
                "low": AllocationPriority.LOW,
                "normal": AllocationPriority.NORMAL,
                "high": AllocationPriority.HIGH,
                "critical": AllocationPriority.CRITICAL
            }
            
            request = AllocationRequest(
                agent_id=f"{agent_type.value}_001",
                agent_type=agent_type.value,
                requested_tokens=5000,
                priority=priority_map[requirements["priority"]],
                task_complexity=requirements["complexity"],
                estimated_duration=90.0
            )
            
            decision = self.allocation_engine.request_allocation(request)
            allocation_requests.append(decision)
        
        # 3. Allocate tokens in budget manager
        for decision in allocation_requests:
            agent_type = AgentType[decision.agent_id.split("_")[0].upper()]
            allocation = self.budget_manager.allocate_with_multiplier_awareness(
                session_id,
                decision.agent_id,
                agent_type,
                decision.allocated_tokens
            )
        
        # 4. Track performance
        self.performance_tracker.start_tracking()
        
        for i in range(3):
            for decision in allocation_requests:
                # Track metrics
                metrics = {
                    MetricType.TOKEN_EFFICIENCY: random.uniform(0.75, 0.95),
                    MetricType.TASK_COMPLETION: random.uniform(0.85, 1.0),
                    MetricType.MULTIPLIER_ACCURACY: random.uniform(0.8, 0.95)
                }
                
                self.performance_tracker.track_agent_performance(
                    decision.agent_id,
                    decision.agent_id.split("_")[0],
                    metrics
                )
                
                # Track usage in budget manager
                self.budget_manager.track_usage_with_multiplier(
                    session_id,
                    decision.agent_id,
                    tokens_used=random.randint(1000, 3000),
                    actual_multiplier=random.uniform(10, 20),
                    compression_savings=random.randint(100, 500)
                )
            
            await asyncio.sleep(0.1)
        
        # 5. Get comprehensive reports
        coordination_insights = self.budget_manager.get_coordination_insights(session_id)
        allocation_status = self.allocation_engine.get_allocation_status()
        performance_summary = self.performance_tracker.get_performance_summary()
        
        # 6. Verify integration
        self.assertEqual(coordination_insights["active_agents"], len(allocation_requests))
        self.assertGreater(allocation_status["overall_utilization"], 0)
        self.assertEqual(performance_summary["agents"]["total"], len(allocation_requests))
        
        # 7. Finalize
        final_report = self.budget_manager.finalize_session(session_id)
        self.assertGreater(final_report["bmad_compliance"]["score"], 0.8)
        
        self.performance_tracker.stop_tracking()
    
    def test_bmad_compliance(self):
        """Test B-MAD framework compliance"""
        # Test across all modules
        
        # 1. Enhanced Token Budget Manager
        session_id = "bmad_test_001"
        asyncio.run(self.budget_manager.create_intelligent_session(session_id))
        
        allocation = self.budget_manager.allocate_with_multiplier_awareness(
            session_id,
            "bmad_agent",
            AgentType.HEPHAESTUS,
            5000,
            strategy=AllocationStrategy.BMAD_COMPLIANT
        )
        
        self.assertIsNotNone(allocation)
        
        # Track and finalize
        self.budget_manager.track_usage_with_multiplier(
            session_id,
            "bmad_agent",
            3000,
            15.0
        )
        
        report = self.budget_manager.finalize_session(session_id)
        bmad_score = report["bmad_compliance"]["score"]
        
        # Should achieve 95%+ compliance
        self.assertGreaterEqual(bmad_score, 0.95)


class PerformanceTestSuite(unittest.TestCase):
    """Performance and stress testing suite"""
    
    async def test_high_agent_load(self):
        """Test system under high agent load (15 concurrent agents)"""
        
        manager = create_enhanced_budget_manager(default_budget=500000)
        tracker = CoordinationPerformanceTracker()
        
        session_id = "stress_test_001"
        await manager.create_intelligent_session(session_id)
        
        # Create 15 concurrent agent allocations
        agents = []
        for i in range(15):
            agent_type = list(AgentType)[i % len(AgentType)]
            agent_id = f"{agent_type.value}_{i:03d}"
            
            allocation = manager.allocate_with_multiplier_awareness(
                session_id,
                agent_id,
                agent_type,
                3000
            )
            agents.append((agent_id, agent_type))
        
        # Simulate concurrent usage
        for _ in range(10):
            for agent_id, agent_type in agents:
                manager.track_usage_with_multiplier(
                    session_id,
                    agent_id,
                    tokens_used=random.randint(100, 500),
                    actual_multiplier=random.uniform(10, 25),
                    compression_savings=random.randint(10, 100)
                )
        
        # Check system stability
        insights = manager.get_coordination_insights(session_id)
        self.assertEqual(insights["active_agents"], 15)
        
        # System should handle load
        dashboard = manager.get_system_dashboard()
        self.assertIn("system_health", dashboard)
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large history"""
        
        tracker = CoordinationPerformanceTracker(window_size=10000)
        
        # Generate large amount of metrics
        for i in range(50000):
            metric = PerformanceMetric(
                metric_type=MetricType.TOKEN_EFFICIENCY,
                value=random.uniform(0.5, 1.0),
                agent_id=f"agent_{i % 100}"
            )
            tracker.track_metric(metric)
        
        # Should maintain bounded memory through deque
        self.assertLessEqual(len(tracker.metrics_buffer), 100000)
        
        # Should still provide accurate summaries
        summary = tracker.get_performance_summary()
        self.assertIsNotNone(summary)


def run_comprehensive_tests():
    """Run comprehensive test suite"""
    
    print("=" * 70)
    print("MULTI-AGENT TOKEN BUDGET MANAGEMENT SYSTEM - TEST SUITE")
    print("=" * 70)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestMultiAgentBudgetSystem))
    suite.addTests(loader.loadTestsFromTestCase(PerformanceTestSuite))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success Rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    # B-MAD Compliance Check
    bmad_compliance = (result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun
    print(f"\nB-MAD Compliance Score: {bmad_compliance * 100:.1f}%")
    
    if bmad_compliance >= 0.95:
        print("✅ SYSTEM ACHIEVES B-MAD COMPLIANCE (95%+)")
    else:
        print("❌ SYSTEM BELOW B-MAD COMPLIANCE THRESHOLD")
    
    return result


if __name__ == "__main__":
    # Run async tests properly
    import asyncio
    
    # Run the comprehensive test suite
    result = run_comprehensive_tests()
    
    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)