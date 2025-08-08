#!/usr/bin/env python3
"""
Test Suite for Multi-Tool Coordination Logger
Comprehensive testing with B-MAD compliance validation.

Tests parallel execution tracking, pattern analysis, optimization detection,
and performance overhead constraints.

Author: Hephaestus (B-MAD Enhanced Divine Forge)
Version: 1.0.0
"""

import pytest
import asyncio
import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock
import threading
import tempfile
import shutil

# Import modules to test
from multi_tool_coordination_logger import (
    MultiToolCoordinationLogger,
    ToolType,
    CoordinationPattern,
    OptimizationOpportunity,
    ToolOperation,
    ParallelExecutionGroup,
    PatternAnalyzer,
    OverheadMonitor,
    BMadCoordinationIntegration
)
from aai_token_monitor import AAIAgent

class TestMultiToolCoordinationLogger:
    """Test suite for coordination logger core functionality."""
    
    @pytest.fixture
    def temp_log_dir(self):
        """Create temporary log directory for tests."""
        temp_dir = tempfile.mkdtemp()
        yield temp_dir
        shutil.rmtree(temp_dir)
    
    @pytest.fixture
    def logger(self, temp_log_dir):
        """Create test logger instance."""
        return MultiToolCoordinationLogger(
            log_dir=temp_log_dir,
            enable_realtime_analysis=True,
            max_overhead_percent=2.0
        )
    
    def test_initialization(self, logger, temp_log_dir):
        """Test logger initialization."""
        assert logger.log_dir == Path(temp_log_dir)
        assert logger.enable_realtime_analysis == True
        assert logger.max_overhead_percent == 2.0
        assert len(logger.active_operations) == 0
        assert len(logger.completed_operations) == 0
    
    def test_start_operation(self, logger):
        """Test starting a tool operation."""
        op_id = logger.start_operation(
            tool_type=ToolType.READ,
            agent=AAIAgent.APOLLO,
            file_path="/test/file.py"
        )
        
        assert op_id in logger.active_operations
        operation = logger.active_operations[op_id]
        assert operation.tool_type == ToolType.READ
        assert operation.agent == AAIAgent.APOLLO
        assert operation.file_path == "/test/file.py"
        assert operation.start_time is not None
    
    def test_complete_operation(self, logger):
        """Test completing a tool operation."""
        op_id = logger.start_operation(
            tool_type=ToolType.WRITE,
            agent=AAIAgent.HEPHAESTUS
        )
        
        time.sleep(0.01)  # Simulate work
        logger.complete_operation(op_id, success=True)
        
        assert op_id not in logger.active_operations
        assert len(logger.completed_operations) == 1
        
        completed = logger.completed_operations[0]
        assert completed.operation_id == op_id
        assert completed.success == True
        assert completed.duration_ms > 0
    
    def test_parallel_group_tracking(self, logger):
        """Test parallel execution group tracking."""
        group_id = logger.start_parallel_group([AAIAgent.APOLLO, AAIAgent.ATHENA])
        
        op1 = logger.start_operation(
            tool_type=ToolType.READ,
            agent=AAIAgent.APOLLO,
            parallel_group_id=group_id
        )
        
        op2 = logger.start_operation(
            tool_type=ToolType.SEARCH,
            agent=AAIAgent.ATHENA,
            parallel_group_id=group_id
        )
        
        assert group_id in logger.parallel_groups
        group = logger.parallel_groups[group_id]
        assert len(group.operations) == 2
        assert AAIAgent.APOLLO in group.agent_coordination
        assert AAIAgent.ATHENA in group.agent_coordination
        
        # Complete operations
        time.sleep(0.01)
        logger.complete_operation(op1)
        logger.complete_operation(op2)
        
        assert group.end_time is not None
        assert group.parallelism_efficiency > 0
    
    def test_multi_edit_detection(self, logger):
        """Test detection of MultiEdit opportunities."""
        # Create multiple edits to same file
        for i in range(3):
            op_id = logger.start_operation(
                tool_type=ToolType.EDIT,
                agent=AAIAgent.HEPHAESTUS,
                file_path="/test/file.py"
            )
            time.sleep(0.01)
            logger.complete_operation(op_id)
        
        # Check optimization opportunities
        metrics = logger.get_metrics()
        opportunities = metrics['overall']['optimization_opportunities']
        
        # Should detect MultiEdit opportunity
        assert OptimizationOpportunity.MULTI_EDIT_CANDIDATE.value in str(opportunities)
    
    def test_coordination_event_logging(self, logger, temp_log_dir):
        """Test coordination event logging."""
        logger.log_coordination_event(
            event_type="task_handoff",
            agents=[AAIAgent.APOLLO, AAIAgent.HEPHAESTUS],
            details={"task": "test_task", "status": "initiated"}
        )
        
        # Check log file was created
        log_files = list(Path(temp_log_dir).glob("coordination_*.jsonl"))
        assert len(log_files) == 1
        
        # Verify event was logged
        with open(log_files[0], 'r') as f:
            event = json.loads(f.readline())
            assert event['event_type'] == "task_handoff"
            assert 'apollo' in event['agents']
            assert 'hephaestus' in event['agents']
    
    def test_metrics_calculation(self, logger):
        """Test metrics calculation."""
        # Create mix of operations
        logger.start_operation(ToolType.MULTI_EDIT, AAIAgent.HEPHAESTUS)
        logger.start_operation(ToolType.EDIT, AAIAgent.APOLLO)
        logger.start_operation(ToolType.MCP_SERVER, AAIAgent.ATHENA)
        logger.start_operation(ToolType.ROMAN_COMMAND, AAIAgent.DIONYSUS)
        
        metrics = logger.get_metrics()
        overall = metrics['overall']
        
        assert overall['total_operations'] == 4
        assert overall['multi_edit_usage'] == 1
        assert overall['single_edit_usage'] == 1
        assert overall['mcp_integrations'] == 1
        assert overall['roman_commands'] == 1
    
    def test_optimization_report(self, logger):
        """Test optimization report generation."""
        # Create scenario needing optimization
        for i in range(10):
            op_id = logger.start_operation(
                tool_type=ToolType.EDIT,
                agent=AAIAgent.HEPHAESTUS,
                file_path=f"/test/file{i % 2}.py"  # Edit 2 files repeatedly
            )
            logger.complete_operation(op_id)
        
        report = logger.get_optimization_report()
        
        assert 'recommendations' in report
        assert len(report['recommendations']) > 0
        
        # Should recommend MultiEdit
        multi_edit_rec = [
            r for r in report['recommendations'] 
            if r['type'] == 'use_multi_edit'
        ]
        assert len(multi_edit_rec) > 0
    
    def test_export_logs(self, logger, temp_log_dir):
        """Test log export functionality."""
        # Create some operations
        op1 = logger.start_operation(ToolType.READ, AAIAgent.APOLLO)
        logger.complete_operation(op1)
        
        # Export logs
        export_path = logger.export_logs()
        assert Path(export_path).exists()
        
        # Verify export content
        with open(export_path, 'r') as f:
            data = json.load(f)
            assert 'metrics' in data
            assert 'operations' in data
            assert 'optimization_report' in data
            assert len(data['operations']) == 1

class TestPatternAnalyzer:
    """Test suite for pattern analysis functionality."""
    
    @pytest.fixture
    def analyzer(self):
        """Create pattern analyzer instance."""
        return PatternAnalyzer(window_size=10)
    
    def test_multi_edit_opportunity_detection(self, analyzer):
        """Test detection of MultiEdit opportunities."""
        # Create operations editing same file
        ops = []
        for i in range(3):
            op = ToolOperation(
                operation_id=f"op_{i}",
                tool_type=ToolType.EDIT,
                agent=AAIAgent.HEPHAESTUS,
                start_time=datetime.utcnow() - timedelta(seconds=30-i),
                file_path="/test/file.py"
            )
            ops.append(op)
        
        # Add operations to history
        for op in ops[:-1]:
            analyzer.operation_history.append(op)
        
        # Analyze last operation
        opportunities = analyzer.analyze_operation(ops[-1])
        
        assert OptimizationOpportunity.MULTI_EDIT_CANDIDATE in opportunities
    
    def test_parallel_opportunity_detection(self, analyzer):
        """Test detection of parallel execution opportunities."""
        # Create independent operations
        op1 = ToolOperation(
            operation_id="op_1",
            tool_type=ToolType.READ,
            agent=AAIAgent.APOLLO,
            start_time=datetime.utcnow() - timedelta(seconds=2),
            file_path="/test/file1.py"
        )
        
        op2 = ToolOperation(
            operation_id="op_2",
            tool_type=ToolType.READ,
            agent=AAIAgent.ATHENA,
            start_time=datetime.utcnow() - timedelta(seconds=1),
            file_path="/test/file2.py"
        )
        
        op3 = ToolOperation(
            operation_id="op_3",
            tool_type=ToolType.READ,
            agent=AAIAgent.DIONYSUS,
            start_time=datetime.utcnow(),
            file_path="/test/file3.py"
        )
        
        analyzer.operation_history.append(op1)
        analyzer.operation_history.append(op2)
        
        opportunities = analyzer.analyze_operation(op3)
        
        assert OptimizationOpportunity.PARALLEL_CANDIDATE in opportunities
    
    def test_cache_opportunity_detection(self, analyzer):
        """Test detection of caching opportunities."""
        # Create repeated operations
        for i in range(3):
            op = ToolOperation(
                operation_id=f"op_{i}",
                tool_type=ToolType.READ,
                agent=AAIAgent.APOLLO,
                start_time=datetime.utcnow() - timedelta(seconds=10-i),
                file_path="/test/same_file.py"
            )
            opportunities = analyzer.analyze_operation(op)
            
            if i >= 2:  # Third repetition should trigger cache opportunity
                assert OptimizationOpportunity.CACHE_CANDIDATE in opportunities
    
    def test_delegation_opportunity_detection(self, analyzer):
        """Test detection of delegation opportunities."""
        # Create many operations for single agent
        for i in range(15):
            op = ToolOperation(
                operation_id=f"op_{i}",
                tool_type=ToolType.READ,
                agent=AAIAgent.HEPHAESTUS,
                start_time=datetime.utcnow() - timedelta(seconds=30-i)
            )
            analyzer.operation_history.append(op)
        
        # Next operation should trigger delegation opportunity
        new_op = ToolOperation(
            operation_id="op_new",
            tool_type=ToolType.WRITE,
            agent=AAIAgent.HEPHAESTUS,
            start_time=datetime.utcnow()
        )
        
        opportunities = analyzer.analyze_operation(new_op)
        assert OptimizationOpportunity.DELEGATION_CANDIDATE in opportunities

class TestOverheadMonitor:
    """Test suite for overhead monitoring."""
    
    @pytest.fixture
    def monitor(self):
        """Create overhead monitor instance."""
        return OverheadMonitor(max_overhead_percent=2.0)
    
    def test_measurement(self, monitor):
        """Test overhead measurement."""
        with monitor.measure("test_operation"):
            time.sleep(0.001)  # Simulate 1ms operation
        
        assert len(monitor.measurements) == 1
        measurement = monitor.measurements[0]
        assert measurement['operation'] == "test_operation"
        assert measurement['duration_ms'] >= 1.0
    
    def test_within_limit_check(self, monitor):
        """Test overhead limit checking."""
        # Initially should be within limit (no data)
        assert monitor.is_within_limit() == True
        
        # Add measurements within limit
        for i in range(20):
            with monitor.measure(f"op_{i}"):
                time.sleep(0.0001)  # 0.1ms operations
        
        assert monitor.is_within_limit() == True
        
        # Add slow measurements
        for i in range(10):
            with monitor.measure(f"slow_op_{i}"):
                time.sleep(0.05)  # 50ms operations
        
        # Should now exceed limit
        assert monitor.is_within_limit() == False
    
    def test_metrics(self, monitor):
        """Test metrics calculation."""
        # Add variety of measurements
        durations = [0.001, 0.002, 0.005, 0.001, 0.003]
        
        for i, duration in enumerate(durations):
            with monitor.measure(f"op_{i}"):
                time.sleep(duration)
        
        metrics = monitor.get_metrics()
        
        assert 'average_overhead_ms' in metrics
        assert 'max_overhead_ms' in metrics
        assert 'min_overhead_ms' in metrics
        assert 'overhead_percent' in metrics
        assert 'within_limit' in metrics
        
        # Check reasonable values
        assert metrics['average_overhead_ms'] > 0
        assert metrics['max_overhead_ms'] >= metrics['average_overhead_ms']
        assert metrics['min_overhead_ms'] <= metrics['average_overhead_ms']

class TestBMadIntegration:
    """Test B-MAD methodology integration."""
    
    @pytest.fixture
    def logger(self):
        """Create logger with B-MAD integration."""
        temp_dir = tempfile.mkdtemp()
        logger = MultiToolCoordinationLogger(log_dir=temp_dir)
        return logger
    
    @pytest.fixture
    def integrator(self, logger):
        """Create B-MAD integrator."""
        return BMadCoordinationIntegration(logger)
    
    def test_validation(self, integrator):
        """Test B-MAD standards validation."""
        # Valid operations
        valid_ops = [
            ToolOperation(
                operation_id="op_1",
                tool_type=ToolType.READ,
                agent=AAIAgent.APOLLO,
                start_time=datetime.utcnow(),
                metadata={'purpose': 'Read configuration'},
                success=True
            )
        ]
        
        assert integrator.validate_coordination(valid_ops) == True
        
        # Invalid operations (no purpose)
        invalid_ops = [
            ToolOperation(
                operation_id="op_2",
                tool_type=ToolType.WRITE,
                agent=AAIAgent.HEPHAESTUS,
                start_time=datetime.utcnow(),
                metadata={},  # Missing purpose
                success=True
            )
        ]
        
        assert integrator.validate_coordination(invalid_ops) == False
        
        # Failed operation without error message
        failed_ops = [
            ToolOperation(
                operation_id="op_3",
                tool_type=ToolType.EDIT,
                agent=AAIAgent.DIONYSUS,
                start_time=datetime.utcnow(),
                metadata={'purpose': 'Edit file'},
                success=False,
                error_message=None  # Missing error details
            )
        ]
        
        assert integrator.validate_coordination(failed_ops) == False
    
    def test_standards_enforcement(self, integrator):
        """Test B-MAD standards enforcement."""
        # Roman command operation
        roman_op = ToolOperation(
            operation_id="roman_1",
            tool_type=ToolType.ROMAN_COMMAND,
            agent=AAIAgent.ATHENA,
            start_time=datetime.utcnow(),
            metadata={}
        )
        
        integrator.enforce_standards(roman_op)
        
        assert 'pattern' in roman_op.metadata
        assert roman_op.metadata['pattern'] == 'standard_roman_v4'
        assert roman_op.metadata['bmad_compliant'] == True
        
        # MCP server operation
        mcp_op = ToolOperation(
            operation_id="mcp_1",
            tool_type=ToolType.MCP_SERVER,
            agent=AAIAgent.GEOMETRIX,
            start_time=datetime.utcnow(),
            metadata={}
        )
        
        integrator.enforce_standards(mcp_op)
        
        assert 'coordination_pattern' in mcp_op.metadata
        assert mcp_op.metadata['coordination_pattern'] == 'established_mcp'
        assert mcp_op.metadata['bmad_compliant'] == True

class TestIntegration:
    """Integration tests for complete system."""
    
    @pytest.fixture
    def system(self):
        """Create complete system for integration testing."""
        temp_dir = tempfile.mkdtemp()
        logger = MultiToolCoordinationLogger(
            log_dir=temp_dir,
            enable_realtime_analysis=True,
            max_overhead_percent=2.0
        )
        integrator = BMadCoordinationIntegration(logger)
        
        yield {
            'logger': logger,
            'integrator': integrator,
            'temp_dir': temp_dir
        }
        
        # Cleanup
        logger.shutdown()
        shutil.rmtree(temp_dir)
    
    def test_end_to_end_workflow(self, system):
        """Test complete workflow from start to finish."""
        logger = system['logger']
        integrator = system['integrator']
        
        # Start parallel group
        group_id = logger.start_parallel_group([
            AAIAgent.APOLLO,
            AAIAgent.HEPHAESTUS,
            AAIAgent.ATHENA
        ])
        
        # Create operations
        operations = []
        
        # Apollo reads files
        op1 = logger.start_operation(
            tool_type=ToolType.READ,
            agent=AAIAgent.APOLLO,
            file_path="/architecture/design.md",
            parallel_group_id=group_id,
            metadata={'purpose': 'Read architecture documentation'}
        )
        operations.append(op1)
        
        # Hephaestus performs MultiEdit
        op2 = logger.start_operation(
            tool_type=ToolType.MULTI_EDIT,
            agent=AAIAgent.HEPHAESTUS,
            file_path="/code/implementation.py",
            parallel_group_id=group_id,
            metadata={'purpose': 'Implement architecture changes'}
        )
        operations.append(op2)
        
        # Athena executes Roman command
        op3 = logger.start_operation(
            tool_type=ToolType.ROMAN_COMMAND,
            agent=AAIAgent.ATHENA,
            parallel_group_id=group_id,
            metadata={'purpose': 'Strategic validation'}
        )
        operations.append(op3)
        
        # Simulate work
        time.sleep(0.05)
        
        # Complete operations
        for op_id in operations:
            logger.complete_operation(op_id, success=True)
        
        # Log coordination event
        logger.log_coordination_event(
            event_type="multi_agent_collaboration",
            agents=[AAIAgent.APOLLO, AAIAgent.HEPHAESTUS, AAIAgent.ATHENA],
            details={
                "task": "architecture_implementation",
                "status": "completed",
                "group_id": group_id
            }
        )
        
        # Validate B-MAD compliance
        completed_ops = logger.completed_operations
        for op in completed_ops:
            integrator.enforce_standards(op)
        
        assert integrator.validate_coordination(completed_ops) == True
        
        # Get metrics
        metrics = logger.get_metrics()
        assert metrics['overall']['total_operations'] == 3
        assert metrics['overall']['parallel_operations'] == 3
        assert metrics['overall']['multi_edit_usage'] == 1
        assert metrics['overall']['roman_commands'] == 1
        
        # Get optimization report
        report = logger.get_optimization_report()
        assert 'recommendations' in report
        
        # Export logs
        export_path = logger.export_logs()
        assert Path(export_path).exists()
        
        # Verify export
        with open(export_path, 'r') as f:
            data = json.load(f)
            assert len(data['operations']) == 3
            assert data['metrics']['overall']['efficiency_score'] > 0
    
    def test_performance_overhead(self, system):
        """Test that logging overhead stays within limits."""
        logger = system['logger']
        
        # Perform many operations rapidly
        start_time = time.perf_counter()
        
        for i in range(100):
            op_id = logger.start_operation(
                tool_type=ToolType.READ,
                agent=AAIAgent.APOLLO,
                metadata={'purpose': f'Test operation {i}'}
            )
            # Minimal work
            time.sleep(0.001)
            logger.complete_operation(op_id)
        
        total_time = time.perf_counter() - start_time
        
        # Check overhead metrics
        metrics = logger.get_metrics()
        overhead_metrics = metrics['overhead']
        
        assert overhead_metrics['within_limit'] == True
        assert overhead_metrics['overhead_percent'] < 2.0
        
        # Verify operations were tracked
        assert len(logger.completed_operations) == 100

# Performance benchmarks
class TestPerformanceBenchmarks:
    """Performance benchmarks for coordination logger."""
    
    @pytest.fixture
    def logger(self):
        """Create logger for benchmarking."""
        temp_dir = tempfile.mkdtemp()
        logger = MultiToolCoordinationLogger(
            log_dir=temp_dir,
            enable_realtime_analysis=False,  # Disable for pure performance test
            max_overhead_percent=2.0
        )
        yield logger
        logger.shutdown()
        shutil.rmtree(temp_dir)
    
    def test_throughput(self, logger):
        """Test operation throughput."""
        num_operations = 1000
        start_time = time.perf_counter()
        
        for i in range(num_operations):
            op_id = logger.start_operation(
                tool_type=ToolType.READ,
                agent=AAIAgent.APOLLO
            )
            logger.complete_operation(op_id)
        
        duration = time.perf_counter() - start_time
        ops_per_second = num_operations / duration
        
        # Should handle at least 1000 ops/second
        assert ops_per_second > 1000
        print(f"Throughput: {ops_per_second:.0f} ops/second")
    
    def test_parallel_scaling(self, logger):
        """Test parallel operation scaling."""
        group_sizes = [2, 5, 10, 20]
        
        for size in group_sizes:
            start_time = time.perf_counter()
            
            group_id = logger.start_parallel_group([AAIAgent.APOLLO] * size)
            
            ops = []
            for i in range(size):
                op_id = logger.start_operation(
                    tool_type=ToolType.READ,
                    agent=AAIAgent.APOLLO,
                    parallel_group_id=group_id
                )
                ops.append(op_id)
            
            for op_id in ops:
                logger.complete_operation(op_id)
            
            duration = time.perf_counter() - start_time
            
            # Should scale linearly or better
            assert duration < size * 0.01  # Max 10ms per operation
            print(f"Parallel group size {size}: {duration*1000:.2f}ms")

if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, "-v", "--tb=short"])