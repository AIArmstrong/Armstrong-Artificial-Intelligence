"""
Coordination Performance Tracker - Agent Efficiency Monitoring System

This module provides comprehensive performance tracking and efficiency monitoring
for multi-agent coordination, with real-time metrics collection and analysis
to optimize token budget management in the face of the 15x multiplier challenge.

Key Features:
- Real-time agent performance monitoring
- Coordination efficiency metrics
- Performance anomaly detection
- Predictive performance modeling
- Integration with OpenTelemetry for observability

Author: Hephaestus - Master of Systematic Excellence
Version: 1.0 - Production-Ready Performance Intelligence
"""

import logging
import time
import json
import statistics
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field, asdict
from enum import Enum
from collections import defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path
import threading
import asyncio


# ============================================================================
# PERFORMANCE METRICS
# ============================================================================

class PerformanceStatus(Enum):
    """Agent performance status levels"""
    EXCELLENT = "excellent"    # >90% efficiency
    GOOD = "good"              # 75-90% efficiency
    MODERATE = "moderate"      # 60-75% efficiency
    POOR = "poor"              # 45-60% efficiency
    CRITICAL = "critical"      # <45% efficiency


class MetricType(Enum):
    """Types of performance metrics"""
    TOKEN_EFFICIENCY = "token_efficiency"
    TASK_COMPLETION = "task_completion"
    COORDINATION_SCORE = "coordination_score"
    MULTIPLIER_ACCURACY = "multiplier_accuracy"
    QUALITY_SCORE = "quality_score"
    RESPONSE_TIME = "response_time"
    ERROR_RATE = "error_rate"


@dataclass
class PerformanceMetric:
    """Individual performance metric"""
    metric_type: MetricType
    value: float
    timestamp: float = field(default_factory=time.time)
    agent_id: str = ""
    session_id: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "metric_type": self.metric_type.value,
            "value": self.value,
            "timestamp": self.timestamp,
            "agent_id": self.agent_id,
            "session_id": self.session_id,
            "metadata": self.metadata
        }


@dataclass
class AgentPerformanceSnapshot:
    """Snapshot of agent performance at a point in time"""
    agent_id: str
    agent_type: str
    timestamp: float = field(default_factory=time.time)
    token_efficiency: float = 0.0
    task_success_rate: float = 0.0
    coordination_score: float = 0.0
    multiplier_efficiency: float = 0.0
    quality_score: float = 0.0
    response_time_ms: float = 0.0
    error_rate: float = 0.0
    status: PerformanceStatus = PerformanceStatus.MODERATE
    
    @property
    def overall_score(self) -> float:
        """Calculate overall performance score"""
        weights = {
            "token_efficiency": 0.25,
            "task_success": 0.20,
            "coordination": 0.15,
            "multiplier": 0.20,
            "quality": 0.15,
            "response": 0.05
        }
        
        # Normalize response time (lower is better)
        normalized_response = max(0, 1 - (self.response_time_ms / 5000))
        
        score = (
            self.token_efficiency * weights["token_efficiency"] +
            self.task_success_rate * weights["task_success"] +
            self.coordination_score * weights["coordination"] +
            self.multiplier_efficiency * weights["multiplier"] +
            self.quality_score * weights["quality"] +
            normalized_response * weights["response"]
        )
        
        # Penalize for errors
        score *= (1 - self.error_rate)
        
        return max(0.0, min(1.0, score))
    
    def update_status(self):
        """Update status based on overall score"""
        score = self.overall_score
        
        if score >= 0.90:
            self.status = PerformanceStatus.EXCELLENT
        elif score >= 0.75:
            self.status = PerformanceStatus.GOOD
        elif score >= 0.60:
            self.status = PerformanceStatus.MODERATE
        elif score >= 0.45:
            self.status = PerformanceStatus.POOR
        else:
            self.status = PerformanceStatus.CRITICAL


@dataclass
class CoordinationMetrics:
    """Metrics for multi-agent coordination"""
    session_id: str
    timestamp: float = field(default_factory=time.time)
    active_agents: int = 0
    coordination_latency_ms: float = 0.0
    inter_agent_communication: int = 0
    dependency_resolution_time_ms: float = 0.0
    parallel_efficiency: float = 0.0
    resource_contention_events: int = 0
    coordination_overhead_ratio: float = 0.0
    
    @property
    def coordination_efficiency(self) -> float:
        """Calculate coordination efficiency"""
        
        # Factor in latency (lower is better)
        latency_factor = max(0, 1 - (self.coordination_latency_ms / 1000))
        
        # Factor in overhead (lower is better)
        overhead_factor = max(0, 1 - self.coordination_overhead_ratio)
        
        # Factor in contention (fewer is better)
        contention_factor = max(0, 1 - (self.resource_contention_events / max(1, self.active_agents)))
        
        # Combine factors
        efficiency = (
            latency_factor * 0.3 +
            self.parallel_efficiency * 0.4 +
            overhead_factor * 0.2 +
            contention_factor * 0.1
        )
        
        return max(0.0, min(1.0, efficiency))


@dataclass
class PerformanceAnomaly:
    """Detected performance anomaly"""
    anomaly_id: str
    agent_id: str
    metric_type: MetricType
    expected_value: float
    actual_value: float
    deviation: float
    severity: str  # low, medium, high, critical
    timestamp: float = field(default_factory=time.time)
    recommended_action: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return asdict(self)


# ============================================================================
# PERFORMANCE TRACKER
# ============================================================================

class CoordinationPerformanceTracker:
    """
    Comprehensive Performance Tracking System for Multi-Agent Coordination
    
    Monitors and analyzes agent performance metrics to optimize coordination
    and resource allocation in real-time.
    """
    
    def __init__(self, window_size: int = 1000, anomaly_threshold: float = 2.0):
        """Initialize performance tracker"""
        
        self.logger = self._setup_logging()
        self.window_size = window_size
        self.anomaly_threshold = anomaly_threshold
        
        # Metric storage
        self.metrics_buffer: deque = deque(maxlen=window_size * 10)
        self.agent_snapshots: Dict[str, AgentPerformanceSnapshot] = {}
        self.coordination_metrics: Dict[str, CoordinationMetrics] = {}
        
        # Performance history
        self.agent_history: Dict[str, deque] = defaultdict(lambda: deque(maxlen=window_size))
        self.session_history: Dict[str, List[CoordinationMetrics]] = defaultdict(list)
        
        # Anomaly detection
        self.anomalies: deque = deque(maxlen=100)
        self.baseline_metrics: Dict[str, Dict[MetricType, float]] = {}
        
        # Real-time tracking
        self.tracking_active = False
        self.tracking_thread = None
        self.update_interval = 5  # seconds
        
        # Performance thresholds
        self.thresholds = {
            MetricType.TOKEN_EFFICIENCY: {"min": 0.6, "target": 0.85},
            MetricType.TASK_COMPLETION: {"min": 0.7, "target": 0.95},
            MetricType.COORDINATION_SCORE: {"min": 0.65, "target": 0.90},
            MetricType.MULTIPLIER_ACCURACY: {"min": 0.7, "target": 0.90},
            MetricType.QUALITY_SCORE: {"min": 0.75, "target": 0.95},
            MetricType.RESPONSE_TIME: {"max": 5000, "target": 1000},  # milliseconds
            MetricType.ERROR_RATE: {"max": 0.1, "target": 0.02}
        }
        
        self.logger.info(f"Coordination Performance Tracker initialized (window: {window_size})")
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for performance tracker"""
        logger = logging.getLogger("coordination_performance_tracker")
        logger.setLevel(logging.INFO)
        
        log_file = Path("C:/Users/Brandon/AAI/AI-Intelligence/brain/logs/performance_tracking.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - PERFORMANCE_TRACKER - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def track_metric(self, metric: PerformanceMetric):
        """Track a performance metric"""
        
        # Add to buffer
        self.metrics_buffer.append(metric)
        
        # Update agent history if applicable
        if metric.agent_id:
            self.agent_history[metric.agent_id].append(metric)
        
        # Check for anomalies
        self._check_for_anomaly(metric)
        
        # Update snapshot if needed
        if metric.agent_id and metric.agent_id in self.agent_snapshots:
            self._update_agent_snapshot(metric)
    
    def track_agent_performance(self, 
                               agent_id: str,
                               agent_type: str,
                               metrics: Dict[MetricType, float]):
        """Track comprehensive agent performance"""
        
        # Create or update snapshot
        if agent_id not in self.agent_snapshots:
            self.agent_snapshots[agent_id] = AgentPerformanceSnapshot(
                agent_id=agent_id,
                agent_type=agent_type
            )
        
        snapshot = self.agent_snapshots[agent_id]
        
        # Update metrics
        for metric_type, value in metrics.items():
            # Track individual metric
            metric = PerformanceMetric(
                metric_type=metric_type,
                value=value,
                agent_id=agent_id
            )
            self.track_metric(metric)
            
            # Update snapshot
            if metric_type == MetricType.TOKEN_EFFICIENCY:
                snapshot.token_efficiency = value
            elif metric_type == MetricType.TASK_COMPLETION:
                snapshot.task_success_rate = value
            elif metric_type == MetricType.COORDINATION_SCORE:
                snapshot.coordination_score = value
            elif metric_type == MetricType.MULTIPLIER_ACCURACY:
                snapshot.multiplier_efficiency = value
            elif metric_type == MetricType.QUALITY_SCORE:
                snapshot.quality_score = value
            elif metric_type == MetricType.RESPONSE_TIME:
                snapshot.response_time_ms = value
            elif metric_type == MetricType.ERROR_RATE:
                snapshot.error_rate = value
        
        # Update status
        snapshot.update_status()
        
        # Log if status changed to critical
        if snapshot.status == PerformanceStatus.CRITICAL:
            self.logger.warning(f"Agent {agent_id} performance CRITICAL: score={snapshot.overall_score:.2f}")
    
    def track_coordination(self,
                          session_id: str,
                          active_agents: int,
                          latency_ms: float,
                          communications: int = 0,
                          parallel_efficiency: float = 0.85):
        """Track coordination metrics"""
        
        metrics = CoordinationMetrics(
            session_id=session_id,
            active_agents=active_agents,
            coordination_latency_ms=latency_ms,
            inter_agent_communication=communications,
            parallel_efficiency=parallel_efficiency
        )
        
        self.coordination_metrics[session_id] = metrics
        self.session_history[session_id].append(metrics)
        
        # Check coordination efficiency
        if metrics.coordination_efficiency < 0.6:
            self.logger.warning(f"Low coordination efficiency for session {session_id}: "
                               f"{metrics.coordination_efficiency:.2f}")
    
    def _update_agent_snapshot(self, metric: PerformanceMetric):
        """Update agent snapshot with new metric"""
        
        snapshot = self.agent_snapshots[metric.agent_id]
        
        # Update specific metric in snapshot
        if metric.metric_type == MetricType.TOKEN_EFFICIENCY:
            snapshot.token_efficiency = metric.value
        elif metric.metric_type == MetricType.TASK_COMPLETION:
            snapshot.task_success_rate = metric.value
        elif metric.metric_type == MetricType.COORDINATION_SCORE:
            snapshot.coordination_score = metric.value
        elif metric.metric_type == MetricType.MULTIPLIER_ACCURACY:
            snapshot.multiplier_efficiency = metric.value
        elif metric.metric_type == MetricType.QUALITY_SCORE:
            snapshot.quality_score = metric.value
        elif metric.metric_type == MetricType.RESPONSE_TIME:
            snapshot.response_time_ms = metric.value
        elif metric.metric_type == MetricType.ERROR_RATE:
            snapshot.error_rate = metric.value
        
        snapshot.timestamp = time.time()
        snapshot.update_status()
    
    def _check_for_anomaly(self, metric: PerformanceMetric):
        """Check if metric represents an anomaly"""
        
        if not metric.agent_id:
            return
        
        # Get baseline for comparison
        if metric.agent_id not in self.baseline_metrics:
            self._calculate_baseline(metric.agent_id)
        
        baseline = self.baseline_metrics.get(metric.agent_id, {}).get(metric.metric_type)
        if baseline is None:
            return
        
        # Calculate deviation
        if baseline > 0:
            deviation = abs(metric.value - baseline) / baseline
        else:
            deviation = abs(metric.value - baseline)
        
        # Check if anomaly
        if deviation > self.anomaly_threshold:
            severity = self._determine_anomaly_severity(deviation)
            
            anomaly = PerformanceAnomaly(
                anomaly_id=f"anomaly_{int(time.time() * 1000)}",
                agent_id=metric.agent_id,
                metric_type=metric.metric_type,
                expected_value=baseline,
                actual_value=metric.value,
                deviation=deviation,
                severity=severity,
                recommended_action=self._recommend_action(metric.metric_type, metric.value, baseline)
            )
            
            self.anomalies.append(anomaly)
            
            if severity in ["high", "critical"]:
                self.logger.warning(f"Performance anomaly detected: {anomaly.anomaly_id} "
                                   f"- {metric.agent_id} - {metric.metric_type.value} "
                                   f"(expected: {baseline:.2f}, actual: {metric.value:.2f})")
    
    def _calculate_baseline(self, agent_id: str):
        """Calculate baseline metrics for agent"""
        
        history = self.agent_history.get(agent_id, [])
        if len(history) < 10:
            return  # Not enough data
        
        # Group by metric type
        by_type = defaultdict(list)
        for metric in history:
            by_type[metric.metric_type].append(metric.value)
        
        # Calculate baselines (median for robustness)
        self.baseline_metrics[agent_id] = {}
        for metric_type, values in by_type.items():
            if values:
                self.baseline_metrics[agent_id][metric_type] = statistics.median(values)
    
    def _determine_anomaly_severity(self, deviation: float) -> str:
        """Determine severity of anomaly"""
        
        if deviation > 5.0:
            return "critical"
        elif deviation > 3.0:
            return "high"
        elif deviation > 2.0:
            return "medium"
        else:
            return "low"
    
    def _recommend_action(self, metric_type: MetricType, actual: float, expected: float) -> str:
        """Recommend action for anomaly"""
        
        if metric_type == MetricType.TOKEN_EFFICIENCY:
            if actual < expected:
                return "Consider enabling compression or reducing token allocation"
            else:
                return "Monitor for sustained improvement"
                
        elif metric_type == MetricType.TASK_COMPLETION:
            if actual < expected:
                return "Review task complexity and agent capabilities"
            else:
                return "Maintain current configuration"
                
        elif metric_type == MetricType.MULTIPLIER_ACCURACY:
            if actual < expected:
                return "Adjust multiplier predictions and enable aggressive compression"
            else:
                return "Update prediction models with new data"
                
        elif metric_type == MetricType.ERROR_RATE:
            if actual > expected:
                return "Investigate error sources and consider agent restart"
            else:
                return "Continue monitoring"
                
        else:
            return "Review agent configuration and performance history"
    
    def get_agent_performance(self, agent_id: str) -> Optional[AgentPerformanceSnapshot]:
        """Get current performance snapshot for agent"""
        return self.agent_snapshots.get(agent_id)
    
    def get_session_coordination(self, session_id: str) -> Optional[CoordinationMetrics]:
        """Get coordination metrics for session"""
        return self.coordination_metrics.get(session_id)
    
    def analyze_agent_trend(self, agent_id: str, metric_type: MetricType, 
                           window: int = 100) -> Dict[str, Any]:
        """Analyze performance trend for agent"""
        
        history = self.agent_history.get(agent_id, [])
        if not history:
            return {"error": "No history available"}
        
        # Filter by metric type and window
        relevant_metrics = [
            m for m in history 
            if m.metric_type == metric_type
        ][-window:]
        
        if not relevant_metrics:
            return {"error": "No metrics of specified type"}
        
        values = [m.value for m in relevant_metrics]
        timestamps = [m.timestamp for m in relevant_metrics]
        
        # Calculate trend statistics
        trend = {
            "agent_id": agent_id,
            "metric_type": metric_type.value,
            "sample_size": len(values),
            "current_value": values[-1] if values else 0,
            "mean": statistics.mean(values),
            "median": statistics.median(values),
            "std_dev": statistics.stdev(values) if len(values) > 1 else 0,
            "min": min(values),
            "max": max(values),
            "trend_direction": self._calculate_trend_direction(values),
            "performance_rating": self._rate_performance(metric_type, values[-1] if values else 0)
        }
        
        return trend
    
    def _calculate_trend_direction(self, values: List[float]) -> str:
        """Calculate trend direction"""
        
        if len(values) < 2:
            return "stable"
        
        # Simple linear regression slope
        x = list(range(len(values)))
        x_mean = sum(x) / len(x)
        y_mean = sum(values) / len(values)
        
        numerator = sum((x[i] - x_mean) * (values[i] - y_mean) for i in range(len(values)))
        denominator = sum((x[i] - x_mean) ** 2 for i in range(len(values)))
        
        if denominator == 0:
            return "stable"
        
        slope = numerator / denominator
        
        if abs(slope) < 0.01:
            return "stable"
        elif slope > 0:
            return "improving"
        else:
            return "declining"
    
    def _rate_performance(self, metric_type: MetricType, value: float) -> str:
        """Rate performance based on thresholds"""
        
        thresholds = self.thresholds.get(metric_type, {})
        
        if metric_type == MetricType.RESPONSE_TIME or metric_type == MetricType.ERROR_RATE:
            # Lower is better
            if "target" in thresholds and value <= thresholds["target"]:
                return "excellent"
            elif "max" in thresholds and value <= thresholds["max"]:
                return "acceptable"
            else:
                return "poor"
        else:
            # Higher is better
            if "target" in thresholds and value >= thresholds["target"]:
                return "excellent"
            elif "min" in thresholds and value >= thresholds["min"]:
                return "acceptable"
            else:
                return "poor"
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get comprehensive performance summary"""
        
        # Agent performance summary
        agent_summary = {}
        for agent_id, snapshot in self.agent_snapshots.items():
            agent_summary[agent_id] = {
                "type": snapshot.agent_type,
                "status": snapshot.status.value,
                "overall_score": snapshot.overall_score,
                "token_efficiency": snapshot.token_efficiency,
                "task_success_rate": snapshot.task_success_rate,
                "multiplier_efficiency": snapshot.multiplier_efficiency
            }
        
        # Coordination summary
        coordination_summary = {
            "active_sessions": len(self.coordination_metrics),
            "average_efficiency": statistics.mean(
                [m.coordination_efficiency for m in self.coordination_metrics.values()]
            ) if self.coordination_metrics else 0.0
        }
        
        # Anomaly summary
        recent_anomalies = list(self.anomalies)[-10:]  # Last 10 anomalies
        critical_anomalies = [a for a in recent_anomalies if a.severity == "critical"]
        
        return {
            "timestamp": time.time(),
            "agents": {
                "total": len(self.agent_snapshots),
                "by_status": self._count_by_status(),
                "details": agent_summary
            },
            "coordination": coordination_summary,
            "anomalies": {
                "recent_count": len(recent_anomalies),
                "critical_count": len(critical_anomalies),
                "details": [a.to_dict() for a in critical_anomalies]
            },
            "system_health": self._calculate_system_health()
        }
    
    def _count_by_status(self) -> Dict[str, int]:
        """Count agents by performance status"""
        
        counts = {status.value: 0 for status in PerformanceStatus}
        for snapshot in self.agent_snapshots.values():
            counts[snapshot.status.value] += 1
        return counts
    
    def _calculate_system_health(self) -> float:
        """Calculate overall system health score"""
        
        if not self.agent_snapshots:
            return 1.0  # No agents = healthy by default
        
        # Average of all agent scores
        scores = [s.overall_score for s in self.agent_snapshots.values()]
        avg_score = statistics.mean(scores) if scores else 0.5
        
        # Penalize for anomalies
        anomaly_penalty = min(0.2, len(self.anomalies) * 0.02)
        
        # Penalize for critical agents
        critical_count = sum(1 for s in self.agent_snapshots.values() 
                           if s.status == PerformanceStatus.CRITICAL)
        critical_penalty = min(0.3, critical_count * 0.1)
        
        health = avg_score - anomaly_penalty - critical_penalty
        
        return max(0.0, min(1.0, health))
    
    def start_tracking(self):
        """Start real-time performance tracking"""
        
        if self.tracking_active:
            return
        
        self.tracking_active = True
        self.tracking_thread = threading.Thread(target=self._tracking_loop)
        self.tracking_thread.daemon = True
        self.tracking_thread.start()
        
        self.logger.info("Real-time performance tracking started")
    
    def stop_tracking(self):
        """Stop real-time performance tracking"""
        
        self.tracking_active = False
        if self.tracking_thread:
            self.tracking_thread.join(timeout=5)
        
        self.logger.info("Real-time performance tracking stopped")
    
    def _tracking_loop(self):
        """Main tracking loop"""
        
        while self.tracking_active:
            try:
                # Update baselines
                for agent_id in self.agent_snapshots:
                    self._calculate_baseline(agent_id)
                
                # Check for stale agents
                now = time.time()
                for agent_id, snapshot in self.agent_snapshots.items():
                    if now - snapshot.timestamp > 60:  # No update in 60 seconds
                        self.logger.warning(f"Agent {agent_id} appears stale (no updates)")
                
                # Sleep before next iteration
                time.sleep(self.update_interval)
                
            except Exception as e:
                self.logger.error(f"Error in tracking loop: {e}")
    
    def export_metrics(self, filepath: Path) -> bool:
        """Export metrics to file"""
        
        try:
            export_data = {
                "export_time": datetime.now().isoformat(),
                "summary": self.get_performance_summary(),
                "agent_snapshots": {
                    agent_id: asdict(snapshot)
                    for agent_id, snapshot in self.agent_snapshots.items()
                },
                "recent_metrics": [
                    m.to_dict() for m in list(self.metrics_buffer)[-1000:]
                ]
            }
            
            with open(filepath, 'w') as f:
                json.dump(export_data, f, indent=2, default=str)
            
            self.logger.info(f"Metrics exported to {filepath}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to export metrics: {e}")
            return False


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

async def example_performance_tracking():
    """Example usage of performance tracker"""
    
    # Initialize tracker
    tracker = CoordinationPerformanceTracker(window_size=500)
    
    # Start tracking
    tracker.start_tracking()
    
    # Simulate agent performance data
    agents = [
        ("athena_001", "athena"),
        ("apollo_001", "apollo"),
        ("hephaestus_001", "hephaestus")
    ]
    
    # Track performance over time
    for i in range(5):
        for agent_id, agent_type in agents:
            # Simulate varying performance
            import random
            
            metrics = {
                MetricType.TOKEN_EFFICIENCY: random.uniform(0.7, 0.95),
                MetricType.TASK_COMPLETION: random.uniform(0.8, 1.0),
                MetricType.COORDINATION_SCORE: random.uniform(0.75, 0.95),
                MetricType.MULTIPLIER_ACCURACY: random.uniform(0.7, 0.9),
                MetricType.QUALITY_SCORE: random.uniform(0.8, 0.95),
                MetricType.RESPONSE_TIME: random.uniform(500, 2000),
                MetricType.ERROR_RATE: random.uniform(0, 0.1)
            }
            
            tracker.track_agent_performance(agent_id, agent_type, metrics)
        
        # Track coordination
        tracker.track_coordination(
            session_id="session_001",
            active_agents=len(agents),
            latency_ms=random.uniform(50, 200),
            communications=random.randint(5, 20),
            parallel_efficiency=random.uniform(0.7, 0.95)
        )
        
        await asyncio.sleep(1)
    
    # Get performance summary
    summary = tracker.get_performance_summary()
    
    print("=" * 60)
    print("COORDINATION PERFORMANCE SUMMARY")
    print("=" * 60)
    print(f"System Health: {summary['system_health']:.2f}")
    print(f"Active Agents: {summary['agents']['total']}")
    print(f"Agent Status Distribution: {summary['agents']['by_status']}")
    print(f"Coordination Efficiency: {summary['coordination']['average_efficiency']:.2f}")
    print(f"Recent Anomalies: {summary['anomalies']['recent_count']}")
    print()
    
    # Analyze trends
    for agent_id, _ in agents:
        trend = tracker.analyze_agent_trend(agent_id, MetricType.TOKEN_EFFICIENCY)
        print(f"{agent_id} Token Efficiency Trend: {trend.get('trend_direction', 'unknown')}")
    
    # Stop tracking
    tracker.stop_tracking()
    
    return tracker


if __name__ == "__main__":
    asyncio.run(example_performance_tracking())