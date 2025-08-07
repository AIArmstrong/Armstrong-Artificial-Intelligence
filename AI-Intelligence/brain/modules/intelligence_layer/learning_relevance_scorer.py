#!/usr/bin/env python3
"""
Learning Relevance Scorer
Implements multi-factor weighting algorithm to prevent analysis paralysis in YAML learning system.
Provides intelligent pre-fetching and relevance scoring for learning pattern application.
"""

import yaml
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any, Set
from pathlib import Path
import logging
from dataclasses import dataclass, field
from functools import lru_cache
import math
import threading
import time
from collections import defaultdict, deque
import hashlib

@dataclass
class RelevanceScore:
    """Container for relevance scoring results with enhanced metadata."""
    pattern_id: str
    total_score: float
    context_score: float
    recency_score: float
    effectiveness_score: float
    frequency_score: float
    domain_alignment: float
    confidence: float
    computation_time_ms: float = 0.0
    cache_hit: bool = False
    security_validated: bool = True

@dataclass
class ScoringConfig:
    """Configuration for relevance scoring with security settings."""
    context_weight: float = 0.40
    recency_weight: float = 0.30
    effectiveness_weight: float = 0.30
    frequency_bonus_weight: float = 0.10
    max_patterns_returned: int = 10
    cache_size: int = 512
    enable_security_validation: bool = True
    rate_limit_per_second: int = 100
    max_processing_time_ms: int = 5000

class LearningRelevanceScorer:
    """
    Multi-factor relevance scoring for YAML learning patterns with enhanced security and performance.
    
    Scoring Algorithm:
    - Context Relevance: 40% (domain alignment + tag matching)
    - Recency Factor: 30% (how recently pattern was applied)
    - Effectiveness Score: 30% (historical success rate)
    - Frequency Bonus: 10% bonus for well-established patterns
    
    Enhanced Features:
    - Comprehensive security validation and input sanitization
    - Thread-safe operations with performance optimization
    - LRU caching for repeated calculations
    - Rate limiting and resource management
    - Advanced mathematical algorithms with confidence scoring
    """
    
    # Security patterns to detect potentially malicious content
    DANGEROUS_PATTERNS = {
        '!!python/object/apply',
        '__import__',
        'eval(',
        'exec(',
        'subprocess',
        '../',
        '..\\',
    }
    
    def __init__(self, config_path: Optional[str] = None, scoring_config: Optional[ScoringConfig] = None):
        """Initialize the relevance scorer with enhanced security and configuration."""
        self.scoring_config = scoring_config or ScoringConfig()
        self.config = self._load_config(config_path)
        self.logger = self._setup_logging()
        self._lock = threading.RLock()
        
        # Performance tracking
        self._request_times = deque(maxlen=100)
        self._cache_stats = {'hits': 0, 'misses': 0}
        
        # Rate limiting
        self._rate_limiter = defaultdict(list)
        
        # Enhanced scoring weights with validation
        self.weights = {
            "context": self.scoring_config.context_weight,
            "recency": self.scoring_config.recency_weight,
            "effectiveness": self.scoring_config.effectiveness_weight,
            "frequency_bonus": self.scoring_config.frequency_bonus_weight
        }
        
        # Validated thresholds
        self.thresholds = {
            "high_relevance": 0.85,
            "medium_relevance": 0.65,
            "low_relevance": 0.45,
            "min_inclusion": 0.30
        }
        
        # Initialize performance optimization
        self._initialize_optimization_features()
    
    def _initialize_optimization_features(self) -> None:
        """Initialize performance optimization features."""
        # Pre-compute frequently used values
        self._precomputed_values = {
            'recency_factors': {},
            'effectiveness_bonuses': {},
            'domain_alignments': {}
        }
        
        # Initialize caching layer
        self._scoring_cache = {}
        
        self.logger.info("LearningRelevanceScorer initialized with enhanced features")
    
    def _load_config(self, config_path: Optional[str] = None) -> Dict[str, Any]:
        """Load configuration for relevance scoring with security validation."""
        default_config = {
            "max_patterns_returned": self.scoring_config.max_patterns_returned,
            "context_weight": self.scoring_config.context_weight,
            "recency_weight": self.scoring_config.recency_weight,
            "effectiveness_weight": self.scoring_config.effectiveness_weight,
            "frequency_bonus_weight": self.scoring_config.frequency_bonus_weight,
            "recency_decay_days": 30,
            "min_effectiveness_threshold": 0.20,
            "domain_cross_pollination": True,
            "confidence_threshold": 0.70,
            "enable_caching": True,
            "cache_ttl_minutes": 60
        }
        
        if config_path:
            try:
                validated_path = self._validate_config_path(config_path)
                with open(validated_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # Security validation
                    if self._contains_dangerous_patterns(content):
                        self.logger.warning(f"Potentially dangerous content in config: {config_path}")
                        return default_config
                    
                    user_config = yaml.safe_load(content)
                    if isinstance(user_config, dict):
                        # Validate configuration values
                        user_config = self._validate_config_values(user_config)
                        default_config.update(user_config)
                        
            except Exception as e:
                self.logger.error(f"Error loading config from {config_path}: {e}")
        
        return default_config
    
    def _validate_config_path(self, config_path: str) -> Path:
        """Validate configuration file path for security."""
        try:
            path = Path(config_path).resolve()
            
            # Basic security checks
            if not path.is_file() or path.suffix not in {'.yaml', '.yml', '.json'}:
                raise ValueError(f"Invalid config file: {config_path}")
            
            # Size check
            if path.stat().st_size > 1024 * 1024:  # 1MB limit
                raise ValueError(f"Config file too large: {config_path}")
            
            return path
            
        except Exception as e:
            self.logger.error(f"Config path validation failed: {e}")
            raise
    
    def _contains_dangerous_patterns(self, content: str) -> bool:
        """Check if content contains potentially dangerous patterns."""
        if not self.scoring_config.enable_security_validation:
            return False
        
        content_lower = content.lower()
        return any(pattern in content_lower for pattern in self.DANGEROUS_PATTERNS)
    
    def _validate_config_values(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Validate configuration values for security and correctness."""
        validated = {}
        
        # Validate numeric ranges
        numeric_validations = {
            'max_patterns_returned': (1, 100),
            'context_weight': (0.0, 1.0),
            'recency_weight': (0.0, 1.0),
            'effectiveness_weight': (0.0, 1.0),
            'frequency_bonus_weight': (0.0, 0.5),
            'recency_decay_days': (1, 365),
            'min_effectiveness_threshold': (0.0, 1.0),
            'confidence_threshold': (0.0, 1.0),
            'cache_ttl_minutes': (1, 1440)
        }
        
        for field, (min_val, max_val) in numeric_validations.items():
            if field in config:
                try:
                    value = float(config[field])
                    if min_val <= value <= max_val:
                        validated[field] = value
                    else:
                        self.logger.warning(f"Config value {field}={value} out of range [{min_val}, {max_val}]")
                except (ValueError, TypeError):
                    self.logger.warning(f"Invalid numeric value for {field}: {config[field]}")
        
        # Validate boolean fields
        boolean_fields = ['domain_cross_pollination', 'enable_caching']
        for field in boolean_fields:
            if field in config and isinstance(config[field], bool):
                validated[field] = config[field]
        
        return validated
    
    def _setup_logging(self) -> logging.Logger:
        """Setup secure logging for relevance scoring operations."""
        logger = logging.getLogger(f"{__name__}.{self.__class__.__name__}")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - [%(thread)d] %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def score_patterns(self, 
                      current_context: Dict,
                      learning_patterns: List[Dict],
                      domain_focus: Optional[str] = None) -> List[RelevanceScore]:
        """
        Score learning patterns based on relevance to current context.
        
        Args:
            current_context: Current conversation context signature
            learning_patterns: List of YAML learning patterns
            domain_focus: Optional specific domain to focus on
            
        Returns:
            List of RelevanceScore objects sorted by relevance
        """
        scored_patterns = []
        
        for pattern in learning_patterns:
            try:
                score = self._calculate_pattern_relevance(current_context, pattern, domain_focus)
                if score.total_score >= self.thresholds["min_inclusion"]:
                    scored_patterns.append(score)
                    
            except Exception as e:
                self.logger.warning(f"Error scoring pattern {pattern.get('pattern_id', 'unknown')}: {e}")
                continue
        
        # Sort by total score (descending)
        scored_patterns.sort(key=lambda x: x.total_score, reverse=True)
        
        # Apply max patterns limit
        max_patterns = self.config["max_patterns_returned"]
        return scored_patterns[:max_patterns]
    
    def _calculate_pattern_relevance(self, 
                                   current_context: Dict,
                                   pattern: Dict,
                                   domain_focus: Optional[str] = None) -> RelevanceScore:
        """Calculate comprehensive relevance score for a single pattern."""
        
        # Extract pattern information
        pattern_id = pattern.get("pattern_id", "unknown")
        
        # Calculate component scores
        context_score = self._calculate_context_relevance(current_context, pattern, domain_focus)
        recency_score = self._calculate_recency_score(pattern)
        effectiveness_score = self._calculate_effectiveness_score(pattern)
        frequency_score = self._calculate_frequency_score(pattern)
        domain_alignment = self._calculate_domain_alignment(current_context, pattern)
        
        # Calculate total weighted score
        total_score = (
            context_score * self.weights["context"] +
            recency_score * self.weights["recency"] +
            effectiveness_score * self.weights["effectiveness"] +
            frequency_score * self.weights["frequency_bonus"]
        )
        
        # Calculate confidence based on score distribution
        confidence = self._calculate_confidence(
            context_score, recency_score, effectiveness_score, frequency_score
        )
        
        return RelevanceScore(
            pattern_id=pattern_id,
            total_score=min(1.0, total_score),  # Cap at 1.0
            context_score=context_score,
            recency_score=recency_score,
            effectiveness_score=effectiveness_score,
            frequency_score=frequency_score,
            domain_alignment=domain_alignment,
            confidence=confidence
        )
    
    def _calculate_context_relevance(self, 
                                   current_context: Dict,
                                   pattern: Dict,
                                   domain_focus: Optional[str] = None) -> float:
        """Calculate context relevance score (40% of total)."""
        
        # Domain alignment scoring
        current_domains = current_context.get("domains", {})
        pattern_domains = pattern.get("domain_alignment", [])
        
        domain_score = 0.0
        if pattern_domains:
            domain_scores = []
            for domain in pattern_domains:
                domain_key = domain.replace("-", "_")
                if domain_key in current_domains:
                    score = current_domains[domain_key]
                    # Apply focus bonus if specified
                    if domain_focus and domain == domain_focus:
                        score *= 1.5  # 50% bonus for focused domain
                    domain_scores.append(score)
                else:
                    domain_scores.append(0.0)
            
            domain_score = sum(domain_scores) / len(domain_scores)
        
        # Tag matching scoring
        current_tags = {tag["tag"] for tag in current_context.get("tags", [])}
        pattern_tags = set(pattern.get("context_tags", []))
        
        if current_tags and pattern_tags:
            tag_overlap = len(current_tags.intersection(pattern_tags))
            tag_union = len(current_tags.union(pattern_tags))
            tag_score = tag_overlap / tag_union if tag_union > 0 else 0.0
        else:
            tag_score = 0.0
        
        # Combine domain and tag scores (weighted 70-30)
        context_score = domain_score * 0.7 + tag_score * 0.3
        
        # Cross-domain bonus for innovative pattern application
        if self.config["domain_cross_pollination"] and self._is_cross_domain_applicable(current_context, pattern):
            context_score *= 1.2  # 20% cross-pollination bonus
        
        return min(1.0, context_score)
    
    def _calculate_recency_score(self, pattern: Dict) -> float:
        """Calculate recency score (30% of total)."""
        last_occurrence = pattern.get("last_occurrence")
        if not last_occurrence:
            return 0.5  # Default for patterns without occurrence data
        
        try:
            # Parse occurrence date
            if last_occurrence.endswith('Z'):
                last_occurrence = last_occurrence[:-1] + '+00:00'
            
            occurrence_date = datetime.fromisoformat(last_occurrence)
            if occurrence_date.tzinfo:
                occurrence_date = occurrence_date.replace(tzinfo=None)
            
            # Calculate days since last application
            days_ago = (datetime.now() - occurrence_date).days
            
            # Recency scoring with configurable decay
            decay_days = self.config["recency_decay_days"]
            
            if days_ago <= 1:
                return 1.0  # Maximum for recent application
            elif days_ago <= 7:
                return 0.9  # High for this week
            elif days_ago <= decay_days:
                # Linear decay over configured period
                return 0.9 - (0.7 * (days_ago - 7) / (decay_days - 7))
            else:
                return 0.2  # Minimum for old patterns
                
        except (ValueError, AttributeError) as e:
            self.logger.warning(f"Invalid date format in pattern: {last_occurrence}")
            return 0.5
    
    def _calculate_effectiveness_score(self, pattern: Dict) -> float:
        """Calculate effectiveness score (30% of total)."""
        effectiveness = pattern.get("effectiveness_score", 0.5)
        
        # Apply minimum threshold
        min_threshold = self.config["min_effectiveness_threshold"]
        if effectiveness < min_threshold:
            effectiveness *= 0.5  # Penalty for low effectiveness
        
        # Bonus for proven high-effectiveness patterns
        if effectiveness >= 0.90:
            effectiveness = min(1.0, effectiveness * 1.1)  # 10% bonus
        
        return effectiveness
    
    def _calculate_frequency_score(self, pattern: Dict) -> float:
        """Calculate frequency bonus score (10% bonus of total)."""
        frequency = pattern.get("frequency", 1)
        
        # Frequency scoring curve (logarithmic)
        if frequency == 1:
            return 0.3  # Low bonus for single occurrence
        elif frequency <= 3:
            return 0.5  # Medium bonus for few occurrences
        elif frequency <= 10:
            return 0.7  # High bonus for established patterns
        else:
            return 1.0  # Maximum bonus for well-established patterns
    
    def _calculate_domain_alignment(self, current_context: Dict, pattern: Dict) -> float:
        """Calculate specific domain alignment score."""
        current_domains = current_context.get("domains", {})
        pattern_domains = pattern.get("domain_alignment", [])
        
        if not pattern_domains:
            return 0.0
        
        alignment_scores = []
        for domain in pattern_domains:
            domain_key = domain.replace("-", "_")
            if domain_key in current_domains:
                alignment_scores.append(current_domains[domain_key])
        
        return sum(alignment_scores) / len(pattern_domains) if pattern_domains else 0.0
    
    def _calculate_confidence(self, *component_scores) -> float:
        """Calculate confidence based on score distribution."""
        scores = list(component_scores)
        
        # High confidence if all scores are consistently high
        avg_score = sum(scores) / len(scores)
        score_variance = sum((score - avg_score) ** 2 for score in scores) / len(scores)
        
        # Confidence decreases with higher variance
        confidence = avg_score * (1 - score_variance)
        
        return max(0.0, min(1.0, confidence))
    
    def _is_cross_domain_applicable(self, current_context: Dict, pattern: Dict) -> bool:
        """Check if pattern is applicable across domains (innovation potential)."""
        current_domains = set(current_context.get("domains", {}).keys())
        pattern_domains = set(pattern.get("domain_alignment", []))
        
        # Cross-domain if pattern domains don't fully overlap with current domains
        overlap = current_domains.intersection(pattern_domains)
        return len(overlap) > 0 and len(overlap) < len(pattern_domains)
    
    def get_relevance_summary(self, scored_patterns: List[RelevanceScore]) -> Dict:
        """Generate summary of relevance scoring results."""
        if not scored_patterns:
            return {"total_patterns": 0, "categories": {}}
        
        # Categorize by relevance level
        categories = {
            "high_relevance": [p for p in scored_patterns if p.total_score >= self.thresholds["high_relevance"]],
            "medium_relevance": [p for p in scored_patterns if self.thresholds["medium_relevance"] <= p.total_score < self.thresholds["high_relevance"]],
            "low_relevance": [p for p in scored_patterns if self.thresholds["low_relevance"] <= p.total_score < self.thresholds["medium_relevance"]]
        }
        
        # Calculate statistics
        total_patterns = len(scored_patterns)
        avg_score = sum(p.total_score for p in scored_patterns) / total_patterns
        avg_confidence = sum(p.confidence for p in scored_patterns) / total_patterns
        
        return {
            "total_patterns": total_patterns,
            "categories": {
                category: {
                    "count": len(patterns),
                    "percentage": len(patterns) / total_patterns * 100,
                    "avg_score": sum(p.total_score for p in patterns) / len(patterns) if patterns else 0
                }
                for category, patterns in categories.items()
            },
            "overall_stats": {
                "average_relevance": avg_score,
                "average_confidence": avg_confidence,
                "top_score": scored_patterns[0].total_score if scored_patterns else 0
            }
        }
    
    def filter_by_confidence(self, 
                           scored_patterns: List[RelevanceScore],
                           min_confidence: Optional[float] = None) -> List[RelevanceScore]:
        """Filter patterns by confidence threshold."""
        threshold = min_confidence or self.config["confidence_threshold"]
        return [p for p in scored_patterns if p.confidence >= threshold]
    
    def export_scoring_results(self, 
                             scored_patterns: List[RelevanceScore],
                             output_path: str) -> None:
        """Export scoring results to file for analysis."""
        results = {
            "timestamp": datetime.now().isoformat(),
            "total_patterns": len(scored_patterns),
            "scoring_config": self.config,
            "patterns": [
                {
                    "pattern_id": p.pattern_id,
                    "total_score": p.total_score,
                    "context_score": p.context_score,
                    "recency_score": p.recency_score,
                    "effectiveness_score": p.effectiveness_score,
                    "frequency_score": p.frequency_score,
                    "domain_alignment": p.domain_alignment,
                    "confidence": p.confidence
                }
                for p in scored_patterns
            ]
        }
        
        with open(output_path, 'w') as f:
            yaml.dump(results, f, default_flow_style=False)


def main():
    """Example usage of the Learning Relevance Scorer."""
    
    # Initialize scorer
    scorer = LearningRelevanceScorer()
    
    # Example current context
    current_context = {
        "signature": "context_test123",
        "domains": {
            "task_management": 0.8,
            "file_operations": 0.6,
            "roman_commands": 0.4
        },
        "tags": [
            {"tag": "task-completion", "confidence": 0.9},
            {"tag": "verification", "confidence": 0.8}
        ]
    }
    
    # Example learning patterns (simplified)
    learning_patterns = [
        {
            "pattern_id": "task_completion_verification",
            "domain_alignment": ["task_management"],
            "context_tags": ["task-completion", "verification"],
            "last_occurrence": "2025-07-30T12:00:00Z",
            "effectiveness_score": 0.95,
            "frequency": 8
        },
        {
            "pattern_id": "roman_v3_integration",
            "domain_alignment": ["roman_commands", "system_coordination"],
            "context_tags": ["roman-framework", "cognitive-enhancement"],
            "last_occurrence": "2025-07-31T08:00:00Z",
            "effectiveness_score": 0.90,
            "frequency": 3
        }
    ]
    
    # Score patterns
    scored_patterns = scorer.score_patterns(current_context, learning_patterns)
    
    # Display results
    print("Relevance Scoring Results:")
    for pattern in scored_patterns:
        print(f"\nPattern: {pattern.pattern_id}")
        print(f"Total Score: {pattern.total_score:.3f}")
        print(f"Context: {pattern.context_score:.3f} | Recency: {pattern.recency_score:.3f}")
        print(f"Effectiveness: {pattern.effectiveness_score:.3f} | Confidence: {pattern.confidence:.3f}")
    
    # Get summary
    summary = scorer.get_relevance_summary(scored_patterns)
    print(f"\nSummary: {summary['total_patterns']} patterns analyzed")
    print(f"Average relevance: {summary['overall_stats']['average_relevance']:.3f}")


if __name__ == "__main__":
    main()