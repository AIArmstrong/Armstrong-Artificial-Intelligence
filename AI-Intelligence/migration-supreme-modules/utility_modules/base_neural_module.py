"""
Base Neural Module Interface
Provides common functionality and interface for all neural modules.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import time
import logging
from dataclasses import dataclass


@dataclass
class NeuralMetrics:
    """Container for neural performance metrics."""
    accuracy: float
    processing_time: float
    confidence: float
    efficiency: float
    timestamp: float


class BaseNeuralModule(ABC):
    """Abstract base class for all neural modules."""
    
    def __init__(self, module_name: str, config: Optional[Dict[str, Any]] = None):
        self.module_name = module_name
        self.config = config or {}
        self.metrics_history: List[NeuralMetrics] = []
        self.is_active = False
        self.logger = logging.getLogger(f"neural.{module_name}")
        
    @abstractmethod
    def process(self, input_data: Any) -> Any:
        """Main processing method - must be implemented by subclasses."""
        pass
    
    @abstractmethod
    def validate_input(self, input_data: Any) -> bool:
        """Validate input data format and content."""
        pass
    
    def activate(self) -> None:
        """Activate the neural module."""
        self.is_active = True
        self.logger.info(f"Neural module {self.module_name} activated")
    
    def deactivate(self) -> None:
        """Deactivate the neural module."""
        self.is_active = False
        self.logger.info(f"Neural module {self.module_name} deactivated")
    
    def record_metrics(self, metrics: NeuralMetrics) -> None:
        """Record performance metrics."""
        self.metrics_history.append(metrics)
        
        # Keep only last 1000 entries to prevent memory bloat
        if len(self.metrics_history) > 1000:
            self.metrics_history = self.metrics_history[-1000:]
    
    def get_recent_performance(self, window_size: int = 10) -> Dict[str, float]:
        """Get average performance metrics from recent operations."""
        if not self.metrics_history:
            return {"accuracy": 0.0, "processing_time": 0.0, "confidence": 0.0, "efficiency": 0.0}
        
        recent_metrics = self.metrics_history[-window_size:]
        return {
            "accuracy": sum(m.accuracy for m in recent_metrics) / len(recent_metrics),
            "processing_time": sum(m.processing_time for m in recent_metrics) / len(recent_metrics),
            "confidence": sum(m.confidence for m in recent_metrics) / len(recent_metrics),
            "efficiency": sum(m.efficiency for m in recent_metrics) / len(recent_metrics)
        }
    
    def reset_metrics(self) -> None:
        """Reset metrics history."""
        self.metrics_history.clear()
        self.logger.info(f"Metrics reset for {self.module_name}")


class NeuralModuleManager:
    """Manages multiple neural modules and their interactions."""
    
    def __init__(self):
        self.modules: Dict[str, BaseNeuralModule] = {}
        self.logger = logging.getLogger("neural.manager")
    
    def register_module(self, module: BaseNeuralModule) -> None:
        """Register a neural module."""
        self.modules[module.module_name] = module
        self.logger.info(f"Registered neural module: {module.module_name}")
    
    def get_module(self, module_name: str) -> Optional[BaseNeuralModule]:
        """Get a neural module by name."""
        return self.modules.get(module_name)
    
    def activate_module(self, module_name: str) -> bool:
        """Activate a specific module."""
        module = self.modules.get(module_name)
        if module:
            module.activate()
            return True
        return False
    
    def deactivate_module(self, module_name: str) -> bool:
        """Deactivate a specific module."""
        module = self.modules.get(module_name)
        if module:
            module.deactivate()
            return True
        return False
    
    def get_system_performance(self) -> Dict[str, Dict[str, float]]:
        """Get performance metrics for all modules."""
        return {
            name: module.get_recent_performance() 
            for name, module in self.modules.items()
        }

