"""
Roman Error Handling Module - Circuit Breakers and Resilience Patterns

This module provides comprehensive error handling, circuit breakers, and resilience
patterns for the Roman Command System to handle failures gracefully.

Author: AAI Enhanced Implementation
Version: 1.0
Created: 2025-01-23
"""

import time
import logging
import threading
from typing import Dict, List, Optional, Any, Callable, Type
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
import functools


class CircuitState(Enum):
    """Circuit breaker states"""
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Circuit is open, calls fail fast
    HALF_OPEN = "half_open" # Testing if service is back


@dataclass
class ErrorMetrics:
    """Error tracking metrics"""
    total_calls: int = 0
    failed_calls: int = 0
    success_calls: int = 0
    last_failure_time: float = 0
    last_success_time: float = 0
    recent_errors: List[str] = field(default_factory=list)
    
    @property
    def failure_rate(self) -> float:
        """Calculate failure rate percentage"""
        if self.total_calls == 0:
            return 0.0
        return (self.failed_calls / self.total_calls) * 100
        
    @property
    def success_rate(self) -> float:
        """Calculate success rate percentage"""
        return 100 - self.failure_rate


@dataclass
class CircuitBreakerConfig:
    """Circuit breaker configuration"""
    failure_threshold: int = 5          # Failures before opening
    failure_rate_threshold: float = 50.0  # Failure rate % before opening
    recovery_timeout: int = 60          # Seconds before trying half-open
    success_threshold: int = 3          # Successes needed to close from half-open
    timeout_seconds: int = 30           # Request timeout
    max_retries: int = 3               # Maximum retry attempts


class CircuitBreaker:
    """
    Circuit breaker implementation for resilient service calls
    
    Protects against cascading failures by failing fast when a service
    is consistently failing and allowing time for recovery.
    """
    
    def __init__(self, name: str, config: CircuitBreakerConfig = None):
        """
        Initialize circuit breaker
        
        Args:
            name: Unique name for this circuit breaker
            config: Configuration parameters
        """
        self.name = name
        self.config = config or CircuitBreakerConfig()
        self.state = CircuitState.CLOSED
        self.metrics = ErrorMetrics()
        self.last_state_change = time.time()
        self.half_open_attempts = 0
        self.lock = threading.RLock()
        
        # Setup logging
        self.logger = logging.getLogger(f"circuit_breaker_{name}")
        
    def call(self, func: Callable, *args, **kwargs) -> Any:
        """
        Execute function with circuit breaker protection
        
        Args:
            func: Function to execute
            *args: Function arguments
            **kwargs: Function keyword arguments
            
        Returns:
            Function result
            
        Raises:
            CircuitBreakerOpenError: When circuit is open
            Exception: Original function exceptions when circuit is closed
        """
        with self.lock:
            current_time = time.time()
            
            # Check if we should transition from OPEN to HALF_OPEN
            if (self.state == CircuitState.OPEN and 
                current_time - self.last_state_change > self.config.recovery_timeout):
                self._transition_to_half_open()
                
            # Fail fast if circuit is open
            if self.state == CircuitState.OPEN:
                self.logger.warning(f"Circuit breaker {self.name} is OPEN - failing fast")
                raise CircuitBreakerOpenError(f"Circuit breaker {self.name} is open")
                
            # Execute the function with retries
            return self._execute_with_retries(func, *args, **kwargs)
            
    def _execute_with_retries(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function with retry logic"""
        last_exception = None
        
        for attempt in range(self.config.max_retries + 1):
            try:
                result = func(*args, **kwargs)
                self._record_success()
                return result
                
            except Exception as e:
                last_exception = e
                self.logger.warning(f"Attempt {attempt + 1} failed for {self.name}: {e}")
                
                if attempt < self.config.max_retries:
                    # Exponential backoff
                    backoff_time = min(2 ** attempt, 30)  # Max 30 seconds
                    time.sleep(backoff_time)
                else:
                    self._record_failure(str(e))
                    
        # All retries exhausted
        raise last_exception
        
    def _record_success(self) -> None:
        """Record successful call"""
        with self.lock:
            self.metrics.total_calls += 1
            self.metrics.success_calls += 1
            self.metrics.last_success_time = time.time()
            
            if self.state == CircuitState.HALF_OPEN:
                self.half_open_attempts += 1
                if self.half_open_attempts >= self.config.success_threshold:
                    self._transition_to_closed()
                    
    def _record_failure(self, error: str) -> None:
        """Record failed call"""
        with self.lock:
            self.metrics.total_calls += 1
            self.metrics.failed_calls += 1
            self.metrics.last_failure_time = time.time()
            self.metrics.recent_errors.append(error)
            
            # Keep only recent errors (last 10)
            if len(self.metrics.recent_errors) > 10:
                self.metrics.recent_errors.pop(0)
                
            # Check if we should open the circuit
            if self._should_open_circuit():
                self._transition_to_open()
                
    def _should_open_circuit(self) -> bool:
        """Determine if circuit should be opened"""
        if self.state == CircuitState.OPEN:
            return False
            
        # Check failure count threshold
        if self.metrics.failed_calls >= self.config.failure_threshold:
            return True
            
        # Check failure rate threshold (only if we have enough data)
        if (self.metrics.total_calls >= 10 and 
            self.metrics.failure_rate >= self.config.failure_rate_threshold):
            return True
            
        return False
        
    def _transition_to_open(self) -> None:
        """Transition circuit to OPEN state"""
        self.state = CircuitState.OPEN
        self.last_state_change = time.time()
        self.logger.error(f"Circuit breaker {self.name} opened - failure rate: {self.metrics.failure_rate:.1f}%")
        
    def _transition_to_half_open(self) -> None:
        """Transition circuit to HALF_OPEN state"""
        self.state = CircuitState.HALF_OPEN
        self.last_state_change = time.time()
        self.half_open_attempts = 0
        self.logger.info(f"Circuit breaker {self.name} half-open - testing service")
        
    def _transition_to_closed(self) -> None:
        """Transition circuit to CLOSED state"""
        self.state = CircuitState.CLOSED
        self.last_state_change = time.time()
        self.half_open_attempts = 0
        self.logger.info(f"Circuit breaker {self.name} closed - service recovered")
        
    def reset(self) -> None:
        """Reset circuit breaker to initial state"""
        with self.lock:
            self.state = CircuitState.CLOSED
            self.metrics = ErrorMetrics()
            self.last_state_change = time.time()
            self.half_open_attempts = 0
            self.logger.info(f"Circuit breaker {self.name} reset")
            
    def get_status(self) -> Dict[str, Any]:
        """Get current circuit breaker status"""
        with self.lock:
            return {
                "name": self.name,
                "state": self.state.value,
                "failure_rate": self.metrics.failure_rate,
                "success_rate": self.metrics.success_rate,
                "total_calls": self.metrics.total_calls,
                "failed_calls": self.metrics.failed_calls,
                "success_calls": self.metrics.success_calls,
                "recent_errors": self.metrics.recent_errors[-3:],  # Last 3 errors
                "last_state_change": self.last_state_change,
                "time_since_change": time.time() - self.last_state_change
            }


class CircuitBreakerOpenError(Exception):
    """Exception raised when circuit breaker is open"""
    pass


class RomanErrorHandler:
    """
    Central error handling system for Roman Command System
    
    Manages circuit breakers, error recovery strategies, and
    resilience patterns for all system components.
    """
    
    def __init__(self):
        """Initialize error handler"""
        self.logger = self._setup_logging()
        self.circuit_breakers: Dict[str, CircuitBreaker] = {}
        self.error_handlers: Dict[Type[Exception], Callable] = {}
        self.global_error_count = 0
        
        # Register default error handlers
        self._register_default_handlers()
        
        self.logger.info("Roman Error Handler initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for error handler"""
        logger = logging.getLogger("roman_error_handler")
        logger.setLevel(logging.INFO)
        
        # Use configurable log path
        try:
            from roman_config import get_roman_config
            config = get_roman_config()
            log_file = Path(config.get_log_file_path("roman_error_handler"))
        except ImportError:
            log_file = Path("/tmp/roman_error_handler.log")
            
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _register_default_handlers(self) -> None:
        """Register default error handlers"""
        import requests
        
        # Network error handlers
        self.error_handlers[requests.exceptions.ConnectionError] = self._handle_connection_error
        self.error_handlers[requests.exceptions.Timeout] = self._handle_timeout_error
        self.error_handlers[requests.exceptions.RequestException] = self._handle_request_error
        
        # File system error handlers
        self.error_handlers[FileNotFoundError] = self._handle_file_not_found
        self.error_handlers[PermissionError] = self._handle_permission_error
        self.error_handlers[OSError] = self._handle_os_error
        
        # Generic handlers
        self.error_handlers[ValueError] = self._handle_value_error
        self.error_handlers[KeyError] = self._handle_key_error
        
    def get_circuit_breaker(self, name: str, config: CircuitBreakerConfig = None) -> CircuitBreaker:
        """
        Get or create a circuit breaker
        
        Args:
            name: Circuit breaker name
            config: Optional configuration
            
        Returns:
            CircuitBreaker: Circuit breaker instance
        """
        if name not in self.circuit_breakers:
            self.circuit_breakers[name] = CircuitBreaker(name, config)
            self.logger.info(f"Created circuit breaker: {name}")
            
        return self.circuit_breakers[name]
        
    def protected_call(self, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """
        Make a protected call using circuit breaker
        
        Args:
            service_name: Name of the service/operation
            func: Function to call
            *args: Function arguments
            **kwargs: Function keyword arguments
            
        Returns:
            Function result
        """
        circuit_breaker = self.get_circuit_breaker(service_name)
        
        try:
            return circuit_breaker.call(func, *args, **kwargs)
        except Exception as e:
            self.global_error_count += 1
            return self._handle_error(e, service_name, func, *args, **kwargs)
            
    def _handle_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle errors using registered handlers"""
        error_type = type(error)
        
        # Try exact type match first
        if error_type in self.error_handlers:
            handler = self.error_handlers[error_type]
            return handler(error, service_name, func, *args, **kwargs)
            
        # Try parent class matches
        for registered_type, handler in self.error_handlers.items():
            if isinstance(error, registered_type):
                return handler(error, service_name, func, *args, **kwargs)
                
        # No specific handler found, use generic handling
        return self._handle_generic_error(error, service_name, func, *args, **kwargs)
        
    def _handle_connection_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle connection errors"""
        self.logger.error(f"Connection error in {service_name}: {error}")
        
        # For connection errors, we might want to try a different endpoint or fail gracefully
        if "openrouter" in service_name.lower():
            # Try fallback for OpenRouter calls
            self.logger.info(f"Attempting fallback for OpenRouter service")
            # Could implement fallback logic here
            
        raise error  # Re-raise for now, could implement fallback
        
    def _handle_timeout_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle timeout errors"""
        self.logger.error(f"Timeout error in {service_name}: {error}")
        raise error
        
    def _handle_request_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle general request errors"""
        self.logger.error(f"Request error in {service_name}: {error}")
        raise error
        
    def _handle_file_not_found(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle file not found errors"""
        self.logger.error(f"File not found in {service_name}: {error}")
        
        # For file operations, we might want to create missing directories
        if len(args) > 0 and isinstance(args[0], (str, Path)):
            file_path = Path(args[0])
            if not file_path.parent.exists():
                self.logger.info(f"Creating missing directory: {file_path.parent}")
                try:
                    file_path.parent.mkdir(parents=True, exist_ok=True)
                    # Retry the operation
                    return func(*args, **kwargs)
                except Exception as create_error:
                    self.logger.error(f"Failed to create directory: {create_error}")
                    
        raise error
        
    def _handle_permission_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle permission errors"""
        self.logger.error(f"Permission error in {service_name}: {error}")
        raise error
        
    def _handle_os_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle OS errors"""
        self.logger.error(f"OS error in {service_name}: {error}")
        raise error
        
    def _handle_value_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle value errors"""
        self.logger.error(f"Value error in {service_name}: {error}")
        raise error
        
    def _handle_key_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle key errors"""
        self.logger.error(f"Key error in {service_name}: {error}")
        raise error
        
    def _handle_generic_error(self, error: Exception, service_name: str, func: Callable, *args, **kwargs) -> Any:
        """Handle generic errors"""
        self.logger.error(f"Generic error in {service_name}: {type(error).__name__}: {error}")
        raise error
        
    def get_system_health(self) -> Dict[str, Any]:
        """Get overall system health status"""
        circuit_statuses = {}
        for name, breaker in self.circuit_breakers.items():
            circuit_statuses[name] = breaker.get_status()
            
        open_circuits = [name for name, status in circuit_statuses.items() 
                        if status["state"] == "open"]
        
        return {
            "total_circuit_breakers": len(self.circuit_breakers),
            "open_circuits": len(open_circuits),
            "open_circuit_names": open_circuits,
            "global_error_count": self.global_error_count,
            "circuit_statuses": circuit_statuses,
            "overall_health": "healthy" if len(open_circuits) == 0 else "degraded"
        }
        
    def reset_all_breakers(self) -> None:
        """Reset all circuit breakers"""
        for breaker in self.circuit_breakers.values():
            breaker.reset()
        self.global_error_count = 0
        self.logger.info("All circuit breakers reset")


# Decorator for automatic circuit breaker protection
def circuit_breaker(service_name: str, config: CircuitBreakerConfig = None):
    """
    Decorator to protect functions with circuit breaker
    
    Args:
        service_name: Name of the service
        config: Optional circuit breaker configuration
    """
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            error_handler = get_error_handler()
            return error_handler.protected_call(service_name, func, *args, **kwargs)
        return wrapper
    return decorator


# Global error handler instance
_global_error_handler: Optional[RomanErrorHandler] = None


def get_error_handler() -> RomanErrorHandler:
    """Get global error handler instance"""
    global _global_error_handler
    
    if _global_error_handler is None:
        _global_error_handler = RomanErrorHandler()
        
    return _global_error_handler


# Testing function
def test_error_handling_system():
    """Test Roman error handling system"""
    print("Testing Roman Error Handling System...")
    print("=" * 50)
    
    error_handler = get_error_handler()
    
    # Test circuit breaker creation
    print("1. Circuit Breaker Creation:")
    test_breaker = error_handler.get_circuit_breaker("test_service")
    print(f"   Created circuit breaker: {test_breaker.name}")
    print(f"   Initial state: {test_breaker.state.value}")
    
    # Test protected call with success
    print("\n2. Protected Call Success:")
    def successful_function():
        return "success"
        
    result = error_handler.protected_call("test_service", successful_function)
    print(f"   Result: {result}")
    
    # Test protected call with failure
    print("\n3. Protected Call Failure:")
    def failing_function():
        raise ValueError("Test error")
        
    try:
        error_handler.protected_call("test_service", failing_function)
    except ValueError as e:
        print(f"   Caught expected error: {e}")
    
    # Test system health
    print("\n4. System Health:")
    health = error_handler.get_system_health()
    print(f"   Total circuit breakers: {health['total_circuit_breakers']}")
    print(f"   Open circuits: {health['open_circuits']}")
    print(f"   Overall health: {health['overall_health']}")
    
    # Test decorator
    print("\n5. Decorator Test:")
    
    @circuit_breaker("decorated_service")
    def decorated_function(x: int) -> int:
        if x < 0:
            raise ValueError("Negative input")
        return x * 2
        
    try:
        result = decorated_function(5)
        print(f"   Decorated function result: {result}")
    except Exception as e:
        print(f"   Decorated function error: {e}")
    
    print("\nRoman Error Handling System test completed!")
    return error_handler


if __name__ == "__main__":
    test_error_handler = test_error_handling_system()