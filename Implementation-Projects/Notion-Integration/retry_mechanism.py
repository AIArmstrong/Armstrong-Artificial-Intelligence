"""
Advanced Retry Mechanism with Exponential Backoff
Implements robust error handling and retry strategies for sync operations

Following AAI standards for reliability and fault tolerance.

Created: 2025-08-06  
Author: AAI Intelligence Framework - Hephaestus Forge Standards
"""

import asyncio
import logging
import random
from typing import Callable, Any, Optional, TypeVar, Union, Dict, List
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from functools import wraps
import inspect

logger = logging.getLogger(__name__)

T = TypeVar('T')


class RetryStrategy(Enum):
    """Retry strategy types."""
    EXPONENTIAL = "exponential"
    LINEAR = "linear"
    FIBONACCI = "fibonacci"
    CUSTOM = "custom"


class ErrorCategory(Enum):
    """Categories of errors for different retry behaviors."""
    NETWORK = "network"  # Temporary network issues
    RATE_LIMIT = "rate_limit"  # API rate limiting
    SERVER = "server"  # Server errors (5xx)
    CLIENT = "client"  # Client errors (4xx)
    TIMEOUT = "timeout"  # Operation timeouts
    UNKNOWN = "unknown"  # Unknown errors


@dataclass
class RetryConfig:
    """
    Configuration for retry behavior.
    
    Attributes:
        max_retries: Maximum number of retry attempts
        base_delay: Base delay in seconds between retries
        max_delay: Maximum delay in seconds between retries
        exponential_base: Base for exponential backoff calculation
        jitter: Whether to add random jitter to delays
        jitter_range: Range for random jitter (0.0 to 1.0)
        strategy: Retry strategy to use
        retryable_exceptions: List of exception types to retry
        retryable_status_codes: HTTP status codes to retry
        timeout: Total timeout for all retry attempts
        on_retry_callback: Optional callback on each retry
    """
    max_retries: int = 3
    base_delay: float = 1.0
    max_delay: float = 60.0
    exponential_base: float = 2.0
    jitter: bool = True
    jitter_range: float = 0.3
    strategy: RetryStrategy = RetryStrategy.EXPONENTIAL
    retryable_exceptions: List[type] = field(default_factory=lambda: [
        ConnectionError, TimeoutError, asyncio.TimeoutError
    ])
    retryable_status_codes: List[int] = field(default_factory=lambda: [
        429, 500, 502, 503, 504
    ])
    timeout: Optional[float] = None
    on_retry_callback: Optional[Callable] = None
    
    def should_retry_exception(self, exception: Exception) -> bool:
        """
        Check if exception should trigger retry.
        
        Args:
            exception: Exception to check
            
        Returns:
            True if should retry
        """
        return any(isinstance(exception, exc_type) 
                  for exc_type in self.retryable_exceptions)
    
    def should_retry_status_code(self, status_code: int) -> bool:
        """
        Check if HTTP status code should trigger retry.
        
        Args:
            status_code: HTTP status code
            
        Returns:
            True if should retry
        """
        return status_code in self.retryable_status_codes


@dataclass
class RetryAttempt:
    """Information about a retry attempt."""
    attempt_number: int
    delay: float
    exception: Optional[Exception]
    status_code: Optional[int]
    timestamp: datetime
    succeeded: bool = False
    result: Any = None


class RetryStatistics:
    """Track retry statistics for monitoring."""
    
    def __init__(self):
        self.total_operations = 0
        self.successful_operations = 0
        self.failed_operations = 0
        self.total_retries = 0
        self.retry_success_count = 0
        self.error_categories: Dict[ErrorCategory, int] = {}
        self.attempt_history: List[RetryAttempt] = []
    
    def record_operation(self, succeeded: bool, retry_count: int = 0):
        """Record operation result."""
        self.total_operations += 1
        if succeeded:
            self.successful_operations += 1
            if retry_count > 0:
                self.retry_success_count += 1
        else:
            self.failed_operations += 1
        self.total_retries += retry_count
    
    def record_error(self, category: ErrorCategory):
        """Record error by category."""
        self.error_categories[category] = self.error_categories.get(category, 0) + 1
    
    def get_success_rate(self) -> float:
        """Calculate overall success rate."""
        if self.total_operations == 0:
            return 0.0
        return (self.successful_operations / self.total_operations) * 100
    
    def get_retry_effectiveness(self) -> float:
        """Calculate effectiveness of retries."""
        if self.total_retries == 0:
            return 0.0
        return (self.retry_success_count / self.total_retries) * 100
    
    def get_stats_summary(self) -> Dict[str, Any]:
        """Get summary of retry statistics."""
        return {
            "total_operations": self.total_operations,
            "successful_operations": self.successful_operations,
            "failed_operations": self.failed_operations,
            "success_rate": f"{self.get_success_rate():.1f}%",
            "total_retries": self.total_retries,
            "retry_effectiveness": f"{self.get_retry_effectiveness():.1f}%",
            "error_breakdown": dict(self.error_categories)
        }


class BackoffCalculator:
    """Calculate backoff delays for different strategies."""
    
    @staticmethod
    def exponential(attempt: int, base_delay: float, exponential_base: float) -> float:
        """
        Calculate exponential backoff delay.
        
        Args:
            attempt: Attempt number (1-based)
            base_delay: Base delay in seconds
            exponential_base: Base for exponential calculation
            
        Returns:
            Delay in seconds
        """
        return base_delay * (exponential_base ** (attempt - 1))
    
    @staticmethod
    def linear(attempt: int, base_delay: float) -> float:
        """
        Calculate linear backoff delay.
        
        Args:
            attempt: Attempt number (1-based)
            base_delay: Base delay in seconds
            
        Returns:
            Delay in seconds
        """
        return base_delay * attempt
    
    @staticmethod
    def fibonacci(attempt: int, base_delay: float) -> float:
        """
        Calculate Fibonacci backoff delay.
        
        Args:
            attempt: Attempt number (1-based)
            base_delay: Base delay in seconds
            
        Returns:
            Delay in seconds
        """
        if attempt <= 1:
            return base_delay
        elif attempt == 2:
            return base_delay * 2
        
        # Calculate Fibonacci number
        a, b = 1, 2
        for _ in range(attempt - 2):
            a, b = b, a + b
        
        return base_delay * b
    
    @staticmethod
    def add_jitter(delay: float, jitter_range: float) -> float:
        """
        Add random jitter to delay.
        
        Args:
            delay: Base delay in seconds
            jitter_range: Jitter range (0.0 to 1.0)
            
        Returns:
            Delay with jitter
        """
        jitter = random.uniform(-jitter_range, jitter_range) * delay
        return max(0, delay + jitter)


class RetryManager:
    """
    Manages retry logic with configurable strategies.
    
    Provides both decorator and context manager interfaces for
    flexible retry implementation.
    """
    
    def __init__(self, config: Optional[RetryConfig] = None):
        """
        Initialize retry manager.
        
        Args:
            config: Retry configuration
        """
        self.config = config or RetryConfig()
        self.calculator = BackoffCalculator()
        self.statistics = RetryStatistics()
    
    def calculate_delay(self, attempt: int) -> float:
        """
        Calculate delay for given attempt.
        
        Args:
            attempt: Attempt number (1-based)
            
        Returns:
            Delay in seconds
        """
        if self.config.strategy == RetryStrategy.EXPONENTIAL:
            delay = self.calculator.exponential(
                attempt, 
                self.config.base_delay,
                self.config.exponential_base
            )
        elif self.config.strategy == RetryStrategy.LINEAR:
            delay = self.calculator.linear(attempt, self.config.base_delay)
        elif self.config.strategy == RetryStrategy.FIBONACCI:
            delay = self.calculator.fibonacci(attempt, self.config.base_delay)
        else:
            delay = self.config.base_delay
        
        # Apply max delay cap
        delay = min(delay, self.config.max_delay)
        
        # Add jitter if configured
        if self.config.jitter:
            delay = self.calculator.add_jitter(delay, self.config.jitter_range)
        
        return delay
    
    def categorize_error(self, exception: Exception) -> ErrorCategory:
        """
        Categorize error for statistics.
        
        Args:
            exception: Exception to categorize
            
        Returns:
            Error category
        """
        if isinstance(exception, (ConnectionError, OSError)):
            return ErrorCategory.NETWORK
        elif isinstance(exception, asyncio.TimeoutError):
            return ErrorCategory.TIMEOUT
        elif hasattr(exception, 'status_code'):
            status = exception.status_code
            if status == 429:
                return ErrorCategory.RATE_LIMIT
            elif 500 <= status < 600:
                return ErrorCategory.SERVER
            elif 400 <= status < 500:
                return ErrorCategory.CLIENT
        
        return ErrorCategory.UNKNOWN
    
    async def execute_with_retry(self, func: Callable[..., T], 
                                 *args, **kwargs) -> T:
        """
        Execute function with retry logic.
        
        Args:
            func: Function to execute
            *args: Function arguments
            **kwargs: Function keyword arguments
            
        Returns:
            Function result
            
        Raises:
            Last exception if all retries fail
        """
        attempt = 0
        last_exception = None
        start_time = datetime.now()
        
        while attempt <= self.config.max_retries:
            attempt += 1
            
            try:
                # Check total timeout
                if self.config.timeout:
                    elapsed = (datetime.now() - start_time).total_seconds()
                    if elapsed > self.config.timeout:
                        raise TimeoutError(f"Retry timeout exceeded: {elapsed:.1f}s")
                
                # Execute function
                if inspect.iscoroutinefunction(func):
                    result = await func(*args, **kwargs)
                else:
                    result = func(*args, **kwargs)
                
                # Success
                self.statistics.record_operation(True, attempt - 1)
                
                if attempt > 1:
                    logger.info(f"Operation succeeded after {attempt} attempts")
                
                return result
                
            except Exception as e:
                last_exception = e
                
                # Check if should retry
                should_retry = (
                    attempt <= self.config.max_retries and
                    self.config.should_retry_exception(e)
                )
                
                # Check for HTTP status code
                if hasattr(e, 'status_code'):
                    should_retry = should_retry or self.config.should_retry_status_code(
                        e.status_code
                    )
                
                if not should_retry:
                    self.statistics.record_operation(False, attempt - 1)
                    raise
                
                # Calculate delay
                delay = self.calculate_delay(attempt)
                
                # Log retry attempt
                logger.warning(
                    f"Attempt {attempt} failed: {e}. "
                    f"Retrying in {delay:.1f}s..."
                )
                
                # Record attempt
                retry_attempt = RetryAttempt(
                    attempt_number=attempt,
                    delay=delay,
                    exception=e,
                    status_code=getattr(e, 'status_code', None),
                    timestamp=datetime.now()
                )
                self.statistics.attempt_history.append(retry_attempt)
                
                # Categorize and record error
                category = self.categorize_error(e)
                self.statistics.record_error(category)
                
                # Call retry callback if configured
                if self.config.on_retry_callback:
                    if inspect.iscoroutinefunction(self.config.on_retry_callback):
                        await self.config.on_retry_callback(attempt, e, delay)
                    else:
                        self.config.on_retry_callback(attempt, e, delay)
                
                # Wait before retry
                await asyncio.sleep(delay)
        
        # All retries exhausted
        self.statistics.record_operation(False, self.config.max_retries)
        logger.error(f"All {self.config.max_retries} retry attempts failed")
        raise last_exception


def with_retry(config: Optional[RetryConfig] = None):
    """
    Decorator for adding retry logic to functions.
    
    Args:
        config: Retry configuration
        
    Returns:
        Decorated function with retry logic
    """
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        manager = RetryManager(config)
        
        @wraps(func)
        async def async_wrapper(*args, **kwargs) -> T:
            return await manager.execute_with_retry(func, *args, **kwargs)
        
        @wraps(func)
        def sync_wrapper(*args, **kwargs) -> T:
            # For sync functions, run in event loop
            loop = asyncio.get_event_loop()
            return loop.run_until_complete(
                manager.execute_with_retry(func, *args, **kwargs)
            )
        
        if inspect.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


class CircuitBreaker:
    """
    Circuit breaker pattern for preventing cascading failures.
    
    Monitors failure rates and temporarily blocks operations when
    threshold is exceeded.
    """
    
    def __init__(self, failure_threshold: int = 5, 
                 recovery_timeout: float = 60.0,
                 half_open_requests: int = 1):
        """
        Initialize circuit breaker.
        
        Args:
            failure_threshold: Number of failures before opening circuit
            recovery_timeout: Time in seconds before attempting recovery
            half_open_requests: Number of test requests in half-open state
        """
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.half_open_requests = half_open_requests
        
        self.failure_count = 0
        self.last_failure_time: Optional[datetime] = None
        self.state = "closed"  # closed, open, half_open
        self.half_open_attempts = 0
    
    def is_open(self) -> bool:
        """Check if circuit is open (blocking requests)."""
        if self.state == "open":
            # Check if recovery timeout has passed
            if self.last_failure_time:
                elapsed = (datetime.now() - self.last_failure_time).total_seconds()
                if elapsed >= self.recovery_timeout:
                    self.state = "half_open"
                    self.half_open_attempts = 0
                    logger.info("Circuit breaker entering half-open state")
                    return False
            return True
        return False
    
    def record_success(self):
        """Record successful operation."""
        if self.state == "half_open":
            self.half_open_attempts += 1
            if self.half_open_attempts >= self.half_open_requests:
                # Recovered successfully
                self.state = "closed"
                self.failure_count = 0
                logger.info("Circuit breaker closed (recovered)")
        elif self.state == "closed":
            # Reset failure count on success
            self.failure_count = 0
    
    def record_failure(self):
        """Record failed operation."""
        self.failure_count += 1
        self.last_failure_time = datetime.now()
        
        if self.state == "half_open":
            # Failed during recovery, reopen circuit
            self.state = "open"
            logger.warning("Circuit breaker reopened during recovery")
        elif self.failure_count >= self.failure_threshold:
            # Open circuit
            self.state = "open"
            logger.warning(f"Circuit breaker opened after {self.failure_count} failures")
    
    async def call_with_circuit_breaker(self, func: Callable[..., T],
                                       *args, **kwargs) -> T:
        """
        Call function with circuit breaker protection.
        
        Args:
            func: Function to call
            *args: Function arguments
            **kwargs: Function keyword arguments
            
        Returns:
            Function result
            
        Raises:
            Exception: If circuit is open or function fails
        """
        if self.is_open():
            raise ConnectionError("Circuit breaker is open - service unavailable")
        
        try:
            if inspect.iscoroutinefunction(func):
                result = await func(*args, **kwargs)
            else:
                result = func(*args, **kwargs)
            
            self.record_success()
            return result
            
        except Exception as e:
            self.record_failure()
            raise


# Example usage and testing
async def example_usage():
    """Example of using retry mechanisms."""
    
    # Configure retry with exponential backoff
    config = RetryConfig(
        max_retries=5,
        base_delay=1.0,
        max_delay=30.0,
        strategy=RetryStrategy.EXPONENTIAL,
        jitter=True
    )
    
    manager = RetryManager(config)
    
    # Example function that might fail
    @with_retry(config)
    async def unreliable_api_call():
        """Simulated unreliable API call."""
        if random.random() < 0.7:  # 70% chance of failure
            raise ConnectionError("Network error")
        return {"status": "success"}
    
    try:
        result = await unreliable_api_call()
        print(f"Success: {result}")
    except Exception as e:
        print(f"Failed after retries: {e}")
    
    # Print statistics
    print("\nRetry Statistics:")
    print(manager.statistics.get_stats_summary())


if __name__ == "__main__":
    asyncio.run(example_usage())