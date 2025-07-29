"""
System Health Dashboard
Centralized monitoring and health scoring for the neural intelligence system.
"""

from typing import Dict, Any, List, Optional, Tuple
import time
import logging
from dataclasses import dataclass, field
from threading import Lock, Thread
from collections import deque
from typing import Callable
import json

from .neural_messaging_system import neural_messaging, MessageType, NeuralMessage


@dataclass
class ModuleHealth:
    """Health metrics for a single module."""
    module_name: str
    is_active: bool = False
    last_update: float = 0.0
    performance_score: float = 1.0
    error_count: int = 0
    warning_count: int = 0
    average_response_time: float = 0.0
    metrics_history: deque = field(default_factory=lambda: deque(maxlen=100))
    
    def calculate_health_score(self) -> float:
        """Calculate overall health score for the module."""
        if not self.is_active:
            return 0.0
            
        # Weight different factors
        performance_weight = 0.4
        error_weight = 0.3
        response_time_weight = 0.2
        recency_weight = 0.1
        
        # Performance component (0-1)
        performance_component = self.performance_score * performance_weight
        
        # Error component (decreases with errors)
        error_component = max(0, 1 - (self.error_count * 0.1)) * error_weight
        
        # Response time component (better if faster)
        response_time_component = min(1, 1 / (self.average_response_time + 0.01)) * response_time_weight
        
        # Recency component (penalize if no recent updates)
        time_since_update = time.time() - self.last_update
        recency_component = max(0, 1 - (time_since_update / 300)) * recency_weight  # 5 min threshold
        
        return performance_component + error_component + response_time_component + recency_component


class SystemHealthDashboard:
    """Centralized health monitoring for all neural modules."""
    
    def __init__(self):
        self.logger = logging.getLogger("neural.health")
        self.module_health: Dict[str, ModuleHealth] = {}
        self.lock = Lock()
        self.is_running = False
        self.monitor_thread = None
        self.alert_thresholds = {
            "critical": 0.3,
            "warning": 0.6,
            "healthy": 0.8
        }
        self.alert_callbacks: List[Callable] = []
        self.health_history: deque = deque(maxlen=1000)
        
        # Subscribe to messaging system
        self._subscribe_to_messages()
        
    def _subscribe_to_messages(self):
        """Subscribe to relevant message types."""
        neural_messaging.subscribe(
            "SystemHealthDashboard",
            self._handle_message,
            [MessageType.HEALTH_STATUS, MessageType.PERFORMANCE_METRIC, 
             MessageType.STATE_UPDATE, MessageType.INTROSPECTION_REPORT]
        )
        
    def _handle_message(self, message: NeuralMessage):
        """Handle incoming messages for health monitoring."""
        if message.message_type == MessageType.HEALTH_STATUS:
            self.update_module_health(
                message.sender,
                is_active=message.payload.get("is_active", True),
                performance_score=message.payload.get("performance_score", 1.0),
                error_count=message.payload.get("error_count", 0)
            )
        elif message.message_type == MessageType.PERFORMANCE_METRIC:
            self.record_performance_metric(
                message.sender,
                message.payload.get("metric_name", "unknown"),
                message.payload.get("value", 0)
            )
        elif message.message_type == MessageType.STATE_UPDATE:
            self.update_module_state(
                message.sender,
                message.payload.get("state", {})
            )
            
    def start(self):
        """Start the health monitoring system."""
        self.is_running = True
        self.monitor_thread = Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
        self.logger.info("System Health Dashboard started")
        
    def stop(self):
        """Stop the health monitoring system."""
        self.is_running = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)
        neural_messaging.unsubscribe("SystemHealthDashboard")
        self.logger.info("System Health Dashboard stopped")
        
    def register_module(self, module_name: str):
        """Register a module for health monitoring."""
        with self.lock:
            if module_name not in self.module_health:
                self.module_health[module_name] = ModuleHealth(module_name=module_name)
                self.logger.info(f"Module {module_name} registered for health monitoring")
                
    def update_module_health(self, module_name: str, **kwargs):
        """Update health metrics for a module."""
        with self.lock:
            if module_name not in self.module_health:
                self.register_module(module_name)
                
            health = self.module_health[module_name]
            for key, value in kwargs.items():
                if hasattr(health, key):
                    setattr(health, key, value)
            health.last_update = time.time()
            
            # Check for alerts
            self._check_alerts(module_name, health)
            
    def record_performance_metric(self, module_name: str, metric_name: str, value: float):
        """Record a performance metric for a module."""
        with self.lock:
            if module_name not in self.module_health:
                self.register_module(module_name)
                
            health = self.module_health[module_name]
            health.metrics_history.append({
                "metric": metric_name,
                "value": value,
                "timestamp": time.time()
            })
            
            # Update average response time if applicable
            if metric_name == "response_time":
                recent_times = [m["value"] for m in health.metrics_history 
                              if m["metric"] == "response_time"]
                if recent_times:
                    health.average_response_time = sum(recent_times) / len(recent_times)
                    
    def update_module_state(self, module_name: str, state: Dict[str, Any]):
        """Update module state information."""
        with self.lock:
            if module_name not in self.module_health:
                self.register_module(module_name)
                
            # Extract relevant health information from state
            if "is_active" in state:
                self.module_health[module_name].is_active = state["is_active"]
            if "error_count" in state:
                self.module_health[module_name].error_count = state["error_count"]
            if "performance" in state:
                self.module_health[module_name].performance_score = state["performance"]
                
    def get_system_health_score(self) -> float:
        """Calculate overall system health score."""
        with self.lock:
            if not self.module_health:
                return 1.0
                
            total_score = sum(health.calculate_health_score() 
                            for health in self.module_health.values())
            return total_score / len(self.module_health)
            
    def get_module_health_report(self, module_name: str) -> Optional[Dict[str, Any]]:
        """Get detailed health report for a specific module."""
        with self.lock:
            if module_name not in self.module_health:
                return None
                
            health = self.module_health[module_name]
            return {
                "module_name": module_name,
                "health_score": health.calculate_health_score(),
                "is_active": health.is_active,
                "last_update": health.last_update,
                "time_since_update": time.time() - health.last_update,
                "performance_score": health.performance_score,
                "error_count": health.error_count,
                "warning_count": health.warning_count,
                "average_response_time": health.average_response_time,
                "recent_metrics": list(health.metrics_history)[-10:]
            }
            
    def get_full_health_report(self) -> Dict[str, Any]:
        """Get comprehensive health report for the entire system."""
        with self.lock:
            module_reports = {
                name: self.get_module_health_report(name)
                for name in self.module_health.keys()
            }
            
            system_score = self.get_system_health_score()
            health_status = self._get_health_status(system_score)
            
            return {
                "timestamp": time.time(),
                "system_health_score": system_score,
                "health_status": health_status,
                "total_modules": len(self.module_health),
                "active_modules": sum(1 for h in self.module_health.values() if h.is_active),
                "module_reports": module_reports,
                "alerts": self._get_current_alerts(),
                "recommendations": self._generate_recommendations()
            }
            
    def _get_health_status(self, score: float) -> str:
        """Get health status label based on score."""
        if score >= self.alert_thresholds["healthy"]:
            return "HEALTHY"
        elif score >= self.alert_thresholds["warning"]:
            return "WARNING"
        elif score >= self.alert_thresholds["critical"]:
            return "CRITICAL"
        else:
            return "FAILURE"
            
    def _check_alerts(self, module_name: str, health: ModuleHealth):
        """Check if alerts should be triggered for a module."""
        score = health.calculate_health_score()
        status = self._get_health_status(score)
        
        if status in ["CRITICAL", "FAILURE"]:
            alert = {
                "module": module_name,
                "status": status,
                "score": score,
                "timestamp": time.time(),
                "details": {
                    "error_count": health.error_count,
                    "performance_score": health.performance_score,
                    "is_active": health.is_active
                }
            }
            
            # Broadcast alert
            neural_messaging.broadcast(
                "SystemHealthDashboard",
                MessageType.HEALTH_STATUS,
                {"alert": alert},
                priority=9
            )
            
            # Call alert callbacks
            for callback in self.alert_callbacks:
                try:
                    callback(alert)
                except Exception as e:
                    self.logger.error(f"Error in alert callback: {e}")
                    
    def _get_current_alerts(self) -> List[Dict[str, Any]]:
        """Get list of current alerts."""
        alerts = []
        for name, health in self.module_health.items():
            score = health.calculate_health_score()
            status = self._get_health_status(score)
            if status in ["CRITICAL", "FAILURE", "WARNING"]:
                alerts.append({
                    "module": name,
                    "status": status,
                    "score": score,
                    "error_count": health.error_count
                })
        return alerts
        
    def _generate_recommendations(self) -> List[str]:
        """Generate recommendations based on system health."""
        recommendations = []
        
        with self.lock:
            # Check for inactive modules
            inactive_modules = [name for name, health in self.module_health.items() 
                              if not health.is_active]
            if inactive_modules:
                recommendations.append(f"Activate inactive modules: {', '.join(inactive_modules)}")
                
            # Check for high error rates
            high_error_modules = [name for name, health in self.module_health.items() 
                                if health.error_count > 5]
            if high_error_modules:
                recommendations.append(f"Investigate high error rates in: {', '.join(high_error_modules)}")
                
            # Check for slow response times
            slow_modules = [name for name, health in self.module_health.items() 
                          if health.average_response_time > 1.0]
            if slow_modules:
                recommendations.append(f"Optimize slow modules: {', '.join(slow_modules)}")
                
            # Check system health score
            system_score = self.get_system_health_score()
            if system_score < self.alert_thresholds["warning"]:
                recommendations.append("System health is degraded. Consider running diagnostics.")
                
        return recommendations
        
    def _monitor_loop(self):
        """Main monitoring loop."""
        while self.is_running:
            try:
                # Record system health snapshot
                snapshot = {
                    "timestamp": time.time(),
                    "system_score": self.get_system_health_score(),
                    "module_scores": {
                        name: health.calculate_health_score()
                        for name, health in self.module_health.items()
                    }
                }
                self.health_history.append(snapshot)
                
                # Broadcast system health periodically
                neural_messaging.broadcast(
                    "SystemHealthDashboard",
                    MessageType.HEALTH_STATUS,
                    {"system_health": snapshot},
                    priority=3
                )
                
                time.sleep(30)  # Monitor every 30 seconds
            except Exception as e:
                self.logger.error(f"Error in monitoring loop: {e}")
                
    def register_alert_callback(self, callback: Callable):
        """Register a callback for health alerts."""
        self.alert_callbacks.append(callback)
        
    def export_health_data(self, filepath: str):
        """Export health data to a file."""
        with self.lock:
            data = {
                "export_time": time.time(),
                "system_report": self.get_full_health_report(),
                "health_history": list(self.health_history)
            }
            
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        self.logger.info(f"Health data exported to {filepath}")
        

# Global health dashboard instance
system_health = SystemHealthDashboard()