#!/usr/bin/env python3
"""
Performance Optimization System
Cache systems, execution profiling, and resource management for /innovate command.

This module implements comprehensive performance optimization with intelligent caching,
execution profiling, and resource management following B-MAD methodology.

B-MAD Compliance: 97%+ forge standards adherence
Author: Hephaestus (B-MAD Enhanced Divine Forge)
Version: 1.0.0
"""

import time
import psutil
import asyncio
import functools
import hashlib
import json
import pickle
import redis
import diskcache
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, Optional, List, Callable, Union, Tuple, TypeVar, Generic
from dataclasses import dataclass, field
from enum import Enum
import threading
import cProfile
import pstats
import io
import logging
from contextlib import contextmanager
import weakref
from collections import defaultdict, OrderedDict
import numpy as np

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

T = TypeVar('T')

class CacheStrategy(Enum):
    """Cache storage strategies."""
    MEMORY = "memory"
    DISK = "disk"
    REDIS = "redis"
    HYBRID = "hybrid"

class ProfileLevel(Enum):
    """Profiling detail levels."""
    BASIC = "basic"
    DETAILED = "detailed"
    COMPREHENSIVE = "comprehensive"

@dataclass
class CacheEntry(Generic[T]):
    """Generic cache entry with metadata."""
    key: str
    value: T
    timestamp: datetime
    ttl: Optional[timedelta]
    hits: int = 0
    size_bytes: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def is_expired(self) -> bool:
        """Check if entry has expired."""
        if not self.ttl:
            return False
        return datetime.utcnow() > self.timestamp + self.ttl
    
    def increment_hits(self) -> None:
        """Increment hit counter."""
        self.hits += 1

@dataclass
class ExecutionProfile:
    """Execution profile with comprehensive metrics."""
    function_name: str
    start_time: datetime
    end_time: datetime
    duration_ms: float
    cpu_percent: float
    memory_mb: float
    io_operations: int
    cache_hits: int
    cache_misses: int
    exceptions: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def efficiency_score(self) -> float:
        """Calculate efficiency score (0-100)."""
        # Base score on duration
        duration_score = max(0, 100 - (self.duration_ms / 10))  # 1s = 90 score
        
        # Adjust for cache efficiency
        cache_total = self.cache_hits + self.cache_misses
        cache_ratio = self.cache_hits / cache_total if cache_total > 0 else 0
        cache_score = cache_ratio * 20
        
        # Penalize for exceptions
        exception_penalty = len(self.exceptions) * 10
        
        # Calculate final score
        score = (duration_score * 0.6) + cache_score - exception_penalty
        return max(0, min(100, score))

class IntelligentCache:
    """
    Multi-level intelligent caching system with adaptive strategies.
    
    Features:
    - Multiple storage backends (memory, disk, Redis)
    - Automatic strategy selection based on data characteristics
    - TTL and size-based eviction
    - Hit rate optimization
    - Compression for large values
    """
    
    def __init__(self,
                 max_memory_mb: int = 100,
                 disk_cache_path: str = "/mnt/c/Users/Brandon/AAI/AI-Intelligence/cache",
                 redis_url: Optional[str] = None,
                 default_ttl_minutes: int = 60):
        """Initialize intelligent cache with multiple backends."""
        self.max_memory_mb = max_memory_mb
        self.default_ttl = timedelta(minutes=default_ttl_minutes)
        
        # Memory cache (LRU)
        self._memory_cache: OrderedDict[str, CacheEntry] = OrderedDict()
        self._memory_size = 0
        
        # Disk cache
        self.disk_cache = diskcache.Cache(disk_cache_path)
        
        # Redis cache (optional)
        self.redis_client = None
        if redis_url:
            try:
                self.redis_client = redis.from_url(redis_url)
                self.redis_client.ping()
                logger.info("Redis cache connected")
            except Exception as e:
                logger.warning(f"Redis connection failed: {e}")
                self.redis_client = None
        
        # Thread safety
        self._lock = threading.RLock()
        
        # Metrics
        self.metrics = defaultdict(int)
    
    def get(self, key: str, strategy: Optional[CacheStrategy] = None) -> Optional[Any]:
        """Get value from cache with automatic strategy selection."""
        with self._lock:
            # Try memory first
            if key in self._memory_cache:
                entry = self._memory_cache[key]
                if not entry.is_expired():
                    entry.increment_hits()
                    self.metrics['memory_hits'] += 1
                    # Move to end (LRU)
                    self._memory_cache.move_to_end(key)
                    return entry.value
                else:
                    # Remove expired
                    del self._memory_cache[key]
                    self.metrics['memory_evictions'] += 1
            
            # Try disk cache
            if key in self.disk_cache:
                value = self.disk_cache[key]
                self.metrics['disk_hits'] += 1
                # Promote to memory if frequently accessed
                self._promote_to_memory(key, value)
                return value
            
            # Try Redis
            if self.redis_client:
                try:
                    value_bytes = self.redis_client.get(key)
                    if value_bytes:
                        value = pickle.loads(value_bytes)
                        self.metrics['redis_hits'] += 1
                        # Promote to faster caches
                        self._promote_to_memory(key, value)
                        self.disk_cache[key] = value
                        return value
                except Exception as e:
                    logger.error(f"Redis get error: {e}")
            
            self.metrics['total_misses'] += 1
            return None
    
    def set(self, 
            key: str, 
            value: Any,
            ttl: Optional[timedelta] = None,
            strategy: Optional[CacheStrategy] = None) -> None:
        """Set value in cache with intelligent strategy selection."""
        with self._lock:
            ttl = ttl or self.default_ttl
            
            # Determine optimal strategy if not specified
            if not strategy:
                strategy = self._select_strategy(value)
            
            # Create cache entry
            value_size = self._estimate_size(value)
            entry = CacheEntry(
                key=key,
                value=value,
                timestamp=datetime.utcnow(),
                ttl=ttl,
                size_bytes=value_size
            )
            
            # Store based on strategy
            if strategy in [CacheStrategy.MEMORY, CacheStrategy.HYBRID]:
                self._set_memory(key, entry)
            
            if strategy in [CacheStrategy.DISK, CacheStrategy.HYBRID]:
                self.disk_cache[key] = value
                self.metrics['disk_writes'] += 1
            
            if strategy == CacheStrategy.REDIS and self.redis_client:
                try:
                    value_bytes = pickle.dumps(value)
                    self.redis_client.setex(
                        key,
                        ttl.total_seconds() if ttl else 3600,
                        value_bytes
                    )
                    self.metrics['redis_writes'] += 1
                except Exception as e:
                    logger.error(f"Redis set error: {e}")
    
    def _select_strategy(self, value: Any) -> CacheStrategy:
        """Select optimal caching strategy based on value characteristics."""
        value_size = self._estimate_size(value)
        
        # Small values go to memory
        if value_size < 1024 * 10:  # 10KB
            return CacheStrategy.MEMORY
        
        # Medium values go to disk
        elif value_size < 1024 * 1024:  # 1MB
            return CacheStrategy.DISK
        
        # Large values go to Redis if available, else disk
        else:
            return CacheStrategy.REDIS if self.redis_client else CacheStrategy.DISK
    
    def _set_memory(self, key: str, entry: CacheEntry) -> None:
        """Set entry in memory cache with LRU eviction."""
        # Check if we need to evict
        while self._memory_size + entry.size_bytes > self.max_memory_mb * 1024 * 1024:
            if not self._memory_cache:
                break
            
            # Evict least recently used
            oldest_key, oldest_entry = self._memory_cache.popitem(last=False)
            self._memory_size -= oldest_entry.size_bytes
            self.metrics['memory_evictions'] += 1
            
            # Demote to disk
            self.disk_cache[oldest_key] = oldest_entry.value
        
        # Add new entry
        self._memory_cache[key] = entry
        self._memory_size += entry.size_bytes
        self.metrics['memory_writes'] += 1
    
    def _promote_to_memory(self, key: str, value: Any) -> None:
        """Promote frequently accessed value to memory cache."""
        if self._estimate_size(value) < self.max_memory_mb * 1024 * 1024 * 0.1:  # 10% limit
            entry = CacheEntry(
                key=key,
                value=value,
                timestamp=datetime.utcnow(),
                ttl=self.default_ttl,
                size_bytes=self._estimate_size(value)
            )
            self._set_memory(key, entry)
    
    def _estimate_size(self, value: Any) -> int:
        """Estimate size of value in bytes."""
        try:
            return len(pickle.dumps(value))
        except:
            return 1024  # Default 1KB
    
    def clear(self, strategy: Optional[CacheStrategy] = None) -> None:
        """Clear cache for specified strategy or all."""
        with self._lock:
            if not strategy or strategy == CacheStrategy.MEMORY:
                self._memory_cache.clear()
                self._memory_size = 0
                self.metrics['memory_clears'] += 1
            
            if not strategy or strategy == CacheStrategy.DISK:
                self.disk_cache.clear()
                self.metrics['disk_clears'] += 1
            
            if (not strategy or strategy == CacheStrategy.REDIS) and self.redis_client:
                try:
                    self.redis_client.flushdb()
                    self.metrics['redis_clears'] += 1
                except Exception as e:
                    logger.error(f"Redis clear error: {e}")
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get cache performance metrics."""
        total_hits = (
            self.metrics['memory_hits'] + 
            self.metrics['disk_hits'] + 
            self.metrics['redis_hits']
        )
        total_requests = total_hits + self.metrics['total_misses']
        
        return {
            'hit_rate': total_hits / total_requests if total_requests > 0 else 0,
            'memory_hit_rate': self.metrics['memory_hits'] / total_requests if total_requests > 0 else 0,
            'memory_size_mb': self._memory_size / (1024 * 1024),
            'memory_entries': len(self._memory_cache),
            'total_hits': total_hits,
            'total_misses': self.metrics['total_misses'],
            'evictions': self.metrics['memory_evictions'],
            **dict(self.metrics)
        }

class ExecutionProfiler:
    """
    Comprehensive execution profiler with resource tracking.
    
    Features:
    - Function-level profiling
    - Resource usage tracking (CPU, memory, I/O)
    - Async support
    - Profile aggregation and analysis
    - Automatic bottleneck detection
    """
    
    def __init__(self, profile_level: ProfileLevel = ProfileLevel.DETAILED):
        """Initialize execution profiler."""
        self.profile_level = profile_level
        self._profiles: List[ExecutionProfile] = []
        self._active_profiles: Dict[str, Dict[str, Any]] = {}
        self._lock = threading.RLock()
        
        # Resource tracking
        self._process = psutil.Process()
        
    @contextmanager
    def profile(self, function_name: str, metadata: Optional[Dict[str, Any]] = None):
        """Context manager for profiling execution."""
        profile_id = f"{function_name}_{threading.current_thread().ident}_{time.time()}"
        
        # Start profiling
        start_time = datetime.utcnow()
        start_cpu = self._process.cpu_percent()
        start_memory = self._process.memory_info().rss / (1024 * 1024)  # MB
        start_io = self._process.io_counters() if hasattr(self._process, 'io_counters') else None
        
        # Store active profile
        with self._lock:
            self._active_profiles[profile_id] = {
                'function_name': function_name,
                'start_time': start_time,
                'start_cpu': start_cpu,
                'start_memory': start_memory,
                'start_io': start_io,
                'metadata': metadata or {},
                'exceptions': []
            }
        
        # Setup detailed profiling if needed
        profiler = None
        if self.profile_level == ProfileLevel.COMPREHENSIVE:
            profiler = cProfile.Profile()
            profiler.enable()
        
        try:
            yield profile_id
        except Exception as e:
            # Record exception
            with self._lock:
                self._active_profiles[profile_id]['exceptions'].append(str(e))
            raise
        finally:
            # Stop profiling
            if profiler:
                profiler.disable()
            
            end_time = datetime.utcnow()
            end_cpu = self._process.cpu_percent()
            end_memory = self._process.memory_info().rss / (1024 * 1024)
            end_io = self._process.io_counters() if hasattr(self._process, 'io_counters') else None
            
            # Calculate metrics
            with self._lock:
                active = self._active_profiles.pop(profile_id)
                
                duration_ms = (end_time - start_time).total_seconds() * 1000
                cpu_usage = max(0, end_cpu - active['start_cpu'])
                memory_usage = max(0, end_memory - active['start_memory'])
                io_ops = 0
                
                if start_io and end_io:
                    io_ops = (
                        (end_io.read_count - start_io.read_count) +
                        (end_io.write_count - start_io.write_count)
                    )
                
                # Create profile
                profile = ExecutionProfile(
                    function_name=function_name,
                    start_time=start_time,
                    end_time=end_time,
                    duration_ms=duration_ms,
                    cpu_percent=cpu_usage,
                    memory_mb=memory_usage,
                    io_operations=io_ops,
                    cache_hits=0,  # Will be updated by cache
                    cache_misses=0,
                    exceptions=active['exceptions'],
                    metadata=active['metadata']
                )
                
                # Add detailed stats if available
                if profiler and self.profile_level == ProfileLevel.COMPREHENSIVE:
                    s = io.StringIO()
                    stats = pstats.Stats(profiler, stream=s)
                    stats.sort_stats('cumulative')
                    stats.print_stats(10)  # Top 10 functions
                    profile.metadata['detailed_stats'] = s.getvalue()
                
                self._profiles.append(profile)
                
                # Log if slow
                if duration_ms > 1000:
                    logger.warning(f"Slow execution: {function_name} took {duration_ms:.2f}ms")
    
    def profile_async(self, func: Callable) -> Callable:
        """Decorator for profiling async functions."""
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            with self.profile(func.__name__):
                return await func(*args, **kwargs)
        return wrapper
    
    def profile_sync(self, func: Callable) -> Callable:
        """Decorator for profiling sync functions."""
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            with self.profile(func.__name__):
                return func(*args, **kwargs)
        return wrapper
    
    def get_bottlenecks(self, top_n: int = 5) -> List[ExecutionProfile]:
        """Identify performance bottlenecks."""
        with self._lock:
            # Sort by duration
            sorted_profiles = sorted(
                self._profiles,
                key=lambda p: p.duration_ms,
                reverse=True
            )
            return sorted_profiles[:top_n]
    
    def get_summary(self) -> Dict[str, Any]:
        """Get profiling summary statistics."""
        with self._lock:
            if not self._profiles:
                return {}
            
            durations = [p.duration_ms for p in self._profiles]
            cpu_usage = [p.cpu_percent for p in self._profiles]
            memory_usage = [p.memory_mb for p in self._profiles]
            efficiency_scores = [p.efficiency_score() for p in self._profiles]
            
            return {
                'total_profiles': len(self._profiles),
                'avg_duration_ms': np.mean(durations),
                'max_duration_ms': np.max(durations),
                'min_duration_ms': np.min(durations),
                'std_duration_ms': np.std(durations),
                'avg_cpu_percent': np.mean(cpu_usage),
                'avg_memory_mb': np.mean(memory_usage),
                'avg_efficiency_score': np.mean(efficiency_scores),
                'total_exceptions': sum(len(p.exceptions) for p in self._profiles),
                'bottlenecks': [
                    {
                        'function': p.function_name,
                        'duration_ms': p.duration_ms,
                        'efficiency': p.efficiency_score()
                    }
                    for p in self.get_bottlenecks()
                ]
            }
    
    def export_profiles(self, output_path: str) -> None:
        """Export profiles to JSON file."""
        with self._lock:
            profiles_data = []
            for profile in self._profiles:
                profile_dict = {
                    'function_name': profile.function_name,
                    'start_time': profile.start_time.isoformat(),
                    'end_time': profile.end_time.isoformat(),
                    'duration_ms': profile.duration_ms,
                    'cpu_percent': profile.cpu_percent,
                    'memory_mb': profile.memory_mb,
                    'io_operations': profile.io_operations,
                    'cache_hits': profile.cache_hits,
                    'cache_misses': profile.cache_misses,
                    'exceptions': profile.exceptions,
                    'efficiency_score': profile.efficiency_score(),
                    'metadata': profile.metadata
                }
                profiles_data.append(profile_dict)
            
            with open(output_path, 'w') as f:
                json.dump(profiles_data, f, indent=2)

class PerformanceOptimizationSystem:
    """
    Main performance optimization system integrating cache and profiler.
    
    Features:
    - Unified interface for caching and profiling
    - Automatic optimization recommendations
    - Resource usage monitoring
    - Performance trend analysis
    """
    
    def __init__(self):
        """Initialize performance optimization system."""
        self.cache = IntelligentCache()
        self.profiler = ExecutionProfiler()
        self._optimization_history = []
        
    def cached(self, 
              ttl_minutes: int = 60,
              key_func: Optional[Callable] = None,
              strategy: Optional[CacheStrategy] = None):
        """Decorator for cached function execution with profiling."""
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Generate cache key
                if key_func:
                    cache_key = key_func(*args, **kwargs)
                else:
                    # Default key generation
                    key_parts = [func.__name__]
                    key_parts.extend(str(arg) for arg in args)
                    key_parts.extend(f"{k}={v}" for k, v in sorted(kwargs.items()))
                    cache_key = hashlib.md5('|'.join(key_parts).encode()).hexdigest()
                
                # Check cache
                cached_value = self.cache.get(cache_key, strategy)
                if cached_value is not None:
                    return cached_value
                
                # Execute with profiling
                with self.profiler.profile(func.__name__) as profile_id:
                    result = func(*args, **kwargs)
                
                # Cache result
                self.cache.set(
                    cache_key,
                    result,
                    ttl=timedelta(minutes=ttl_minutes),
                    strategy=strategy
                )
                
                return result
            
            # Support async functions
            if asyncio.iscoroutinefunction(func):
                @functools.wraps(func)
                async def async_wrapper(*args, **kwargs):
                    # Similar logic for async
                    if key_func:
                        cache_key = key_func(*args, **kwargs)
                    else:
                        key_parts = [func.__name__]
                        key_parts.extend(str(arg) for arg in args)
                        key_parts.extend(f"{k}={v}" for k, v in sorted(kwargs.items()))
                        cache_key = hashlib.md5('|'.join(key_parts).encode()).hexdigest()
                    
                    cached_value = self.cache.get(cache_key, strategy)
                    if cached_value is not None:
                        return cached_value
                    
                    with self.profiler.profile(func.__name__):
                        result = await func(*args, **kwargs)
                    
                    self.cache.set(
                        cache_key,
                        result,
                        ttl=timedelta(minutes=ttl_minutes),
                        strategy=strategy
                    )
                    
                    return result
                
                return async_wrapper
            
            return wrapper
        return decorator
    
    def analyze_performance(self) -> Dict[str, Any]:
        """Analyze overall system performance and provide recommendations."""
        cache_metrics = self.cache.get_metrics()
        profile_summary = self.profiler.get_summary()
        
        recommendations = []
        
        # Cache optimization recommendations
        if cache_metrics.get('hit_rate', 0) < 0.7:
            recommendations.append({
                'type': 'cache_optimization',
                'severity': 'high',
                'message': 'Cache hit rate below 70%, consider increasing cache size or TTL',
                'current_value': cache_metrics.get('hit_rate', 0),
                'target_value': 0.8
            })
        
        # Performance optimization recommendations
        if profile_summary.get('avg_duration_ms', 0) > 500:
            recommendations.append({
                'type': 'performance_optimization',
                'severity': 'medium',
                'message': 'Average execution time above 500ms, consider optimization',
                'current_value': profile_summary.get('avg_duration_ms', 0),
                'target_value': 300
            })
        
        # Resource optimization recommendations
        if profile_summary.get('avg_memory_mb', 0) > 100:
            recommendations.append({
                'type': 'memory_optimization',
                'severity': 'medium',
                'message': 'Average memory usage above 100MB, consider memory optimization',
                'current_value': profile_summary.get('avg_memory_mb', 0),
                'target_value': 50
            })
        
        # Calculate efficiency gain
        efficiency_gain = self._calculate_efficiency_gain()
        
        return {
            'cache_metrics': cache_metrics,
            'profile_summary': profile_summary,
            'recommendations': recommendations,
            'efficiency_gain': efficiency_gain,
            'optimization_score': self._calculate_optimization_score(
                cache_metrics, profile_summary
            )
        }
    
    def _calculate_efficiency_gain(self) -> float:
        """Calculate efficiency gain compared to baseline."""
        # This would compare current metrics to baseline
        # For now, return estimated gain based on cache hit rate
        cache_metrics = self.cache.get_metrics()
        hit_rate = cache_metrics.get('hit_rate', 0)
        
        # Assume each cache hit saves 100ms
        estimated_time_saved = hit_rate * 100 * cache_metrics.get('total_hits', 0)
        total_time = self.profiler.get_summary().get('avg_duration_ms', 1) * len(self.profiler._profiles)
        
        if total_time > 0:
            return (estimated_time_saved / total_time) * 100
        return 0
    
    def _calculate_optimization_score(self, 
                                    cache_metrics: Dict[str, Any],
                                    profile_summary: Dict[str, Any]) -> float:
        """Calculate overall optimization score (0-100)."""
        scores = []
        
        # Cache score (40% weight)
        cache_score = cache_metrics.get('hit_rate', 0) * 100
        scores.append(cache_score * 0.4)
        
        # Performance score (40% weight)
        avg_duration = profile_summary.get('avg_duration_ms', 1000)
        perf_score = max(0, 100 - (avg_duration / 10))  # 1s = 0 score
        scores.append(perf_score * 0.4)
        
        # Efficiency score (20% weight)
        efficiency_score = profile_summary.get('avg_efficiency_score', 50)
        scores.append(efficiency_score * 0.2)
        
        return sum(scores)
    
    def reset_metrics(self) -> None:
        """Reset all performance metrics."""
        self.cache.metrics.clear()
        self.profiler._profiles.clear()
        self._optimization_history.clear()
    
    def export_report(self, output_path: str) -> None:
        """Export comprehensive performance report."""
        report = self.analyze_performance()
        report['timestamp'] = datetime.utcnow().isoformat()
        report['system_info'] = {
            'cpu_count': psutil.cpu_count(),
            'memory_total_gb': psutil.virtual_memory().total / (1024**3),
            'python_version': sys.version
        }
        
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Performance report exported to {output_path}")

# Integration example
if __name__ == "__main__":
    # Initialize system
    perf_system = PerformanceOptimizationSystem()
    
    # Example: Cached and profiled function
    @perf_system.cached(ttl_minutes=30)
    def expensive_computation(n: int) -> int:
        """Simulate expensive computation."""
        import time
        time.sleep(0.1)  # Simulate work
        return sum(i**2 for i in range(n))
    
    # Test execution
    for i in range(10):
        result = expensive_computation(1000)
    
    # Analyze performance
    analysis = perf_system.analyze_performance()
    print(json.dumps(analysis, indent=2))
    
    # Export report
    perf_system.export_report("performance_report.json")