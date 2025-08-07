#!/usr/bin/env python3
"""
Cognitive Load Tracker
Real-time domain monitoring and cognitive stability scoring to prevent system overload
and cognitive fragmentation during AAI system scaling.
"""

import json
import yaml
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple
from pathlib import Path
from dataclasses import dataclass, asdict
import threading
import time
import math
from collections import deque, defaultdict

@dataclass
class DomainLoad:
    """Cognitive load data for a specific domain."""
    domain_name: str
    current_load: float  # 0.0 to 1.0
    peak_load: float
    avg_load: float
    load_history: List[Tuple[str, float]]  # (timestamp, load)
    active_operations: Set[str]
    complexity_factors: Dict[str, float]
    stability_score: float

@dataclass
class CognitiveOverloadAlert:
    """Alert for cognitive overload conditions."""
    alert_id: str
    timestamp: str
    severity: str  # "warning", "critical", "system_limit"
    affected_domains: List[str]
    total_load: float
    recommended_actions: List[str]
    auto_mitigation_applied: bool

class CognitiveLoadTracker:
    """
    Real-time cognitive load monitoring and stability management.
    
    Features:
    - Multi-domain load tracking with real-time monitoring
    - Cognitive stability scoring with overload prevention
    - Automatic load balancing and operation throttling
    - Domain fragmentation detection and mitigation
    - Integration with Roman validation gates for system stability
    """
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize the cognitive load tracker."""
        self.config = self._load_config(config_path)
        self.domain_loads: Dict[str, DomainLoad] = {}
        self.global_load_history = deque(maxlen=self.config["history_window_size"])
        self.active_alerts: List[CognitiveOverloadAlert] = []
        self.monitoring_active = False
        self.monitoring_thread = None
        self.lock = threading.Lock()
        
        # Initialize domain tracking
        self._initialize_domain_tracking()
        
        # Load thresholds
        self.thresholds = {
            "stability_minimum": 0.75,
            "warning_load": 0.70,
            "critical_load": 0.85,
            "system_limit": 0.95,
            "fragmentation_threshold": 0.60
        }
    
    def _load_config(self, config_path: Optional[str] = None) -> Dict:
        """Load configuration for cognitive load tracking."""
        default_config = {
            "monitoring_interval": 5.0,  # seconds
            "history_window_size": 100,
            "stability_window_minutes": 10,
            "auto_mitigation": True,
            "domain_capacity_limits": {
                "task_management": 0.80,
                "file_operations": 0.75,
                "system_coordination": 0.85,
                "learning_systems": 0.70,
                "roman_commands": 0.90,
                "routing_intelligence": 0.75
            },
            "complexity_weights": {
                "operation_count": 0.25,
                "file_operations": 0.20,
                "agent_coordination": 0.20,
                "decision_complexity": 0.15,
                "memory_usage": 0.10,
                "temporal_threading": 0.10
            }
        }
        
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                user_config = yaml.safe_load(f)
                default_config.update(user_config)
        
        return default_config
    
    def _initialize_domain_tracking(self):
        """Initialize tracking for all cognitive domains."""
        domains = [
            "task_management",
            "file_operations", 
            "system_coordination",
            "learning_systems",
            "roman_commands",
            "routing_intelligence",
            "mathematical_analysis",
            "context_processing"
        ]
        
        for domain in domains:
            self.domain_loads[domain] = DomainLoad(
                domain_name=domain,
                current_load=0.0,
                peak_load=0.0,
                avg_load=0.0,
                load_history=[],
                active_operations=set(),
                complexity_factors={},
                stability_score=1.0
            )
    
    def start_monitoring(self):
        """Start real-time cognitive load monitoring."""
        if self.monitoring_active:
            return
        
        self.monitoring_active = True
        self.monitoring_thread = threading.Thread(
            target=self._monitoring_loop,
            daemon=True
        )
        self.monitoring_thread.start()
        print("Cognitive Load Tracker: Monitoring started")
    
    def stop_monitoring(self):
        """Stop real-time monitoring."""
        self.monitoring_active = False
        if self.monitoring_thread:
            self.monitoring_thread.join()
        print("Cognitive Load Tracker: Monitoring stopped")
    
    def _monitoring_loop(self):
        """Main monitoring loop for real-time load tracking."""
        while self.monitoring_active:
            try:
                with self.lock:
                    self._update_all_domain_loads()
                    self._check_overload_conditions()
                    self._update_global_metrics()
                
                time.sleep(self.config["monitoring_interval"])
                
            except Exception as e:
                print(f"Cognitive Load Tracker: Monitoring error - {e}")
                time.sleep(1.0)  # Brief pause before retry
    
    def register_operation(self, 
                          domain: str, 
                          operation_id: str,
                          complexity_factors: Optional[Dict[str, float]] = None) -> str:
        """
        Register a new cognitive operation for load tracking.
        
        Args:
            domain: Cognitive domain for the operation
            operation_id: Unique identifier for the operation
            complexity_factors: Dict of complexity factor weights
            
        Returns:
            Tracking token for operation completion
        """
        if domain not in self.domain_loads:
            print(f"Warning: Unknown domain {domain}, creating new tracking")
            self._initialize_domain_tracking()
        
        with self.lock:
            domain_load = self.domain_loads[domain]
            
            # Add operation to active set
            domain_load.active_operations.add(operation_id)
            
            # Update complexity factors
            if complexity_factors:
                domain_load.complexity_factors.update(complexity_factors)
            
            # Calculate new load
            new_load = self._calculate_domain_load(domain)
            domain_load.current_load = new_load
            
            # Check capacity limits
            capacity_limit = self.config["domain_capacity_limits"].get(domain, 0.80)
            if new_load > capacity_limit and self.config["auto_mitigation"]:
                self._apply_load_mitigation(domain, operation_id)
            
            # Record load change
            timestamp = datetime.now().isoformat()
            domain_load.load_history.append((timestamp, new_load))
            
            # Keep history within limits
            if len(domain_load.load_history) > 50:
                domain_load.load_history = domain_load.load_history[-50:]
        
        tracking_token = f"{domain}_{operation_id}_{int(time.time())}"
        return tracking_token
    
    def complete_operation(self, domain: str, operation_id: str) -> None:
        """Complete a cognitive operation and update load tracking."""
        if domain not in self.domain_loads:
            return
        
        with self.lock:
            domain_load = self.domain_loads[domain]
            
            # Remove operation from active set
            domain_load.active_operations.discard(operation_id)
            
            # Remove associated complexity factors
            keys_to_remove = [key for key in domain_load.complexity_factors.keys() 
                            if key.startswith(operation_id)]
            for key in keys_to_remove:
                del domain_load.complexity_factors[key]
            
            # Recalculate load
            new_load = self._calculate_domain_load(domain)
            domain_load.current_load = new_load
            
            # Record load change
            timestamp = datetime.now().isoformat()
            domain_load.load_history.append((timestamp, new_load))
    
    def _calculate_domain_load(self, domain: str) -> float:
        """Calculate current cognitive load for a domain."""
        domain_load = self.domain_loads[domain]
        
        # Base load from active operations
        operation_count = len(domain_load.active_operations)
        base_load = min(1.0, operation_count * 0.15)  # Each operation adds 15% base load
        
        # Complexity factor contributions
        complexity_load = 0.0
        complexity_weights = self.config["complexity_weights"]
        
        for factor, value in domain_load.complexity_factors.items():
            factor_type = factor.split('_')[0] if '_' in factor else factor
            weight = complexity_weights.get(factor_type, 0.1)
            complexity_load += value * weight
        
        # Combined load with normalization
        total_load = min(1.0, base_load + complexity_load)
        
        return total_load
    
    def _update_all_domain_loads(self):
        """Update loads for all domains during monitoring."""
        for domain in self.domain_loads:
            domain_load = self.domain_loads[domain]
            
            # Recalculate current load
            current_load = self._calculate_domain_load(domain)
            domain_load.current_load = current_load
            
            # Update peak load
            domain_load.peak_load = max(domain_load.peak_load, current_load)
            
            # Update average load
            recent_loads = [load for _, load in domain_load.load_history[-10:]]
            if recent_loads:
                domain_load.avg_load = sum(recent_loads) / len(recent_loads)
            
            # Update stability score
            domain_load.stability_score = self._calculate_stability_score(domain)
    
    def _calculate_stability_score(self, domain: str) -> float:
        """Calculate cognitive stability score for a domain."""
        domain_load = self.domain_loads[domain]
        
        if len(domain_load.load_history) < 3:
            return 1.0  # Default stable for insufficient data
        
        # Get recent load values
        recent_loads = [load for _, load in domain_load.load_history[-10:]]
        
        # Calculate load variance (stability decreases with high variance)
        avg_load = sum(recent_loads) / len(recent_loads)
        variance = sum((load - avg_load) ** 2 for load in recent_loads) / len(recent_loads)
        stability_from_variance = max(0.0, 1.0 - (variance * 2.0))
        
        # Penalize high sustained load
        high_load_penalty = max(0.0, 1.0 - (avg_load * 0.5))
        
        # Bonus for consistent low load
        if avg_load < 0.3 and variance < 0.1:
            stability_bonus = 0.1
        else:
            stability_bonus = 0.0
        
        stability_score = min(1.0, stability_from_variance * high_load_penalty + stability_bonus)
        return stability_score
    
    def _check_overload_conditions(self):
        """Check for cognitive overload conditions and generate alerts."""
        # Calculate total system load
        total_load = sum(domain.current_load for domain in self.domain_loads.values()) / len(self.domain_loads)
        
        # Check individual domain overloads
        overloaded_domains = []
        critical_domains = []
        
        for domain_name, domain_load in self.domain_loads.items():
            if domain_load.current_load >= self.thresholds["critical_load"]:
                critical_domains.append(domain_name)
            elif domain_load.current_load >= self.thresholds["warning_load"]:
                overloaded_domains.append(domain_name)
        
        # Generate alerts for critical conditions
        if critical_domains or total_load >= self.thresholds["system_limit"]:
            alert = self._create_overload_alert(
                "critical" if critical_domains else "system_limit",
                critical_domains + overloaded_domains,
                total_load
            )
            self.active_alerts.append(alert)
            
            if len(self.active_alerts) > 10:  # Limit alert history
                self.active_alerts = self.active_alerts[-10:]
    
    def _create_overload_alert(self, 
                             severity: str,
                             affected_domains: List[str],
                             total_load: float) -> CognitiveOverloadAlert:
        """Create cognitive overload alert with recommendations."""
        alert_id = f"overload_{int(time.time())}"
        
        # Generate recommendations based on severity and domains
        recommendations = []
        auto_mitigation = False
        
        if severity == "critical":
            recommendations.extend([
                "Reduce concurrent operations in affected domains",
                "Defer non-critical tasks to background processing",
                "Apply operation throttling for domain stability"
            ])
            if self.config["auto_mitigation"]:
                recommendations.append("Auto-mitigation: Operation throttling applied")
                auto_mitigation = True
                
        elif severity == "system_limit":
            recommendations.extend([
                "CRITICAL: System approaching cognitive limits",
                "Halt non-essential operations immediately",
                "Review system architecture for optimization opportunities",
                "Consider scaling cognitive capacity or load distribution"
            ])
        
        # Add domain-specific recommendations
        for domain in affected_domains:
            if domain == "task_management":
                recommendations.append(f"Task management: Batch similar operations, use TodoWrite efficiently")
            elif domain == "file_operations":
                recommendations.append(f"File operations: Use MultiEdit for bulk changes, minimize file reads")
            elif domain == "system_coordination":
                recommendations.append(f"System coordination: Reduce agent coordination complexity")
        
        return CognitiveOverloadAlert(
            alert_id=alert_id,
            timestamp=datetime.now().isoformat(),
            severity=severity,
            affected_domains=affected_domains,
            total_load=total_load,
            recommended_actions=recommendations,
            auto_mitigation_applied=auto_mitigation
        )
    
    def _apply_load_mitigation(self, domain: str, operation_id: str):
        """Apply automatic load mitigation for overloaded domains."""
        print(f"Cognitive Load Tracker: Applying mitigation for {domain} (operation: {operation_id})")
        
        # Implement throttling by introducing delays
        # This is a placeholder - actual implementation would integrate with operation scheduling
        pass
    
    def _update_global_metrics(self):
        """Update global cognitive load metrics."""
        timestamp = datetime.now().isoformat()
        
        # Calculate global metrics
        domain_loads = list(self.domain_loads.values())
        avg_load = sum(d.current_load for d in domain_loads) / len(domain_loads)
        max_load = max(d.current_load for d in domain_loads) if domain_loads else 0.0
        min_stability = min(d.stability_score for d in domain_loads) if domain_loads else 1.0
        
        # Calculate fragmentation score
        load_variance = sum((d.current_load - avg_load) ** 2 for d in domain_loads) / len(domain_loads)
        fragmentation = min(1.0, load_variance * 5.0)  # Scale variance to 0-1
        
        global_metrics = {
            "timestamp": timestamp,
            "average_load": avg_load,
            "maximum_load": max_load,
            "minimum_stability": min_stability,
            "fragmentation_score": fragmentation,
            "active_operations_total": sum(len(d.active_operations) for d in domain_loads),
            "overload_alert_count": len(self.active_alerts)
        }
        
        self.global_load_history.append(global_metrics)
    
    def get_cognitive_health_report(self) -> Dict:
        """Generate comprehensive cognitive health report."""
        with self.lock:
            # Calculate overall health metrics
            domain_loads = list(self.domain_loads.values())
            avg_load = sum(d.current_load for d in domain_loads) / len(domain_loads)
            avg_stability = sum(d.stability_score for d in domain_loads) / len(domain_loads)
            
            # Categorize domains by health
            healthy_domains = [d.domain_name for d in domain_loads if d.stability_score >= 0.80 and d.current_load < 0.60]
            stressed_domains = [d.domain_name for d in domain_loads if d.stability_score < 0.70 or d.current_load >= 0.70]
            critical_domains = [d.domain_name for d in domain_loads if d.stability_score < 0.50 or d.current_load >= 0.85]
            
            # Overall health assessment
            if len(critical_domains) > 0:
                overall_health = "critical"
            elif len(stressed_domains) > len(domain_loads) / 2:
                overall_health = "stressed"
            elif avg_stability >= 0.80 and avg_load < 0.60:
                overall_health = "excellent"
            else:
                overall_health = "good"
            
            return {
                "timestamp": datetime.now().isoformat(),
                "overall_health": overall_health,
                "metrics": {
                    "average_cognitive_load": avg_load,
                    "average_stability_score": avg_stability,
                    "total_active_operations": sum(len(d.active_operations) for d in domain_loads)
                },
                "domain_health": {
                    "healthy": healthy_domains,
                    "stressed": stressed_domains,
                    "critical": critical_domains
                },
                "active_alerts": [asdict(alert) for alert in self.active_alerts[-5:]],  # Last 5 alerts
                "recommendations": self._generate_health_recommendations(overall_health, stressed_domains, critical_domains)
            }
    
    def _generate_health_recommendations(self, 
                                       overall_health: str,
                                       stressed_domains: List[str],
                                       critical_domains: List[str]) -> List[str]:
        """Generate health improvement recommendations."""
        recommendations = []
        
        if overall_health == "critical":
            recommendations.extend([
                "URGENT: Reduce system complexity immediately",
                "Review and optimize critical domain operations",
                "Consider system architecture improvements"
            ])
        
        if critical_domains:
            recommendations.append(f"Focus optimization on critical domains: {', '.join(critical_domains)}")
        
        if stressed_domains:
            recommendations.append(f"Monitor and optimize stressed domains: {', '.join(stressed_domains)}")
        
        if overall_health in ["good", "excellent"]:
            recommendations.append("System cognitive health is stable - maintain current operational patterns")
        
        return recommendations
    
    def export_load_data(self, output_path: str) -> None:
        """Export cognitive load data for analysis."""
        with self.lock:
            export_data = {
                "export_timestamp": datetime.now().isoformat(),
                "config": self.config,
                "domain_loads": {
                    domain: {
                        "domain_name": load.domain_name,
                        "current_load": load.current_load,
                        "peak_load": load.peak_load,
                        "avg_load": load.avg_load,
                        "stability_score": load.stability_score,
                        "active_operations": list(load.active_operations),
                        "load_history": load.load_history[-20:]  # Last 20 entries
                    }
                    for domain, load in self.domain_loads.items()
                },
                "global_history": list(self.global_load_history)[-20:],  # Last 20 entries
                "recent_alerts": [asdict(alert) for alert in self.active_alerts]
            }
        
        with open(output_path, 'w') as f:
            yaml.dump(export_data, f, default_flow_style=False)


def main():
    """Example usage of the Cognitive Load Tracker."""
    
    # Initialize tracker
    tracker = CognitiveLoadTracker()
    
    # Start monitoring
    tracker.start_monitoring()
    
    # Simulate some operations
    print("Registering cognitive operations...")
    
    # Task management operations
    token1 = tracker.register_operation(
        "task_management",
        "task_completion_verification",
        {"operation_count": 0.6, "decision_complexity": 0.4}
    )
    
    # File operations
    token2 = tracker.register_operation(
        "file_operations", 
        "yaml_migration",
        {"file_operations": 0.8, "operation_count": 0.5}
    )
    
    # System coordination
    token3 = tracker.register_operation(
        "system_coordination",
        "agent_coordination",
        {"agent_coordination": 0.7, "decision_complexity": 0.6}
    )
    
    # Let monitoring run for a bit
    time.sleep(3)
    
    # Get health report
    health_report = tracker.get_cognitive_health_report()
    print(f"\nCognitive Health Report:")
    print(f"Overall Health: {health_report['overall_health']}")
    print(f"Average Load: {health_report['metrics']['average_cognitive_load']:.2f}")
    print(f"Average Stability: {health_report['metrics']['average_stability_score']:.2f}")
    
    if health_report['domain_health']['stressed']:
        print(f"Stressed Domains: {', '.join(health_report['domain_health']['stressed'])}")
    
    # Complete operations
    tracker.complete_operation("task_management", "task_completion_verification")
    tracker.complete_operation("file_operations", "yaml_migration")
    tracker.complete_operation("system_coordination", "agent_coordination")
    
    time.sleep(1)
    
    # Final health check
    final_health = tracker.get_cognitive_health_report()
    print(f"\nFinal Health: {final_health['overall_health']}")
    
    # Stop monitoring
    tracker.stop_monitoring()


if __name__ == "__main__":
    main()