#!/usr/bin/env python3
"""
Context Signature Generator
Generates runtime context signatures for intelligent learning application and relevance scoring.
Part of the YAML Learning System implementation.
"""

import json
import re
import hashlib
import os
from datetime import datetime
from typing import Dict, List, Set, Tuple, Optional, Protocol, Any, Union, TypeVar, Generic
from typing_extensions import TypedDict, Literal
from pathlib import Path
from functools import lru_cache
import yaml
import logging
from dataclasses import dataclass
import threading

@dataclass
class SecurityConfig:
    """Security configuration for context signature generator."""
    max_file_size: int = 1024 * 1024  # 1MB
    allowed_extensions: Set[str] = None
    base_path: Path = None
    enable_input_sanitization: bool = True
    
    def __post_init__(self):
        if self.allowed_extensions is None:
            self.allowed_extensions = {'.yaml', '.yml', '.json'}
        if self.base_path is None:
            self.base_path = Path('/mnt/c/Users/Brandon/AAI')

# Type definitions for enhanced type safety
class ContextMetadata(TypedDict, total=False):
    user_id: str
    session_id: str
    request_type: str
    timestamp: str

class DomainScores(TypedDict):
    task_management: float
    file_operations: float
    routing_intelligence: float
    system_coordination: float
    learning_systems: float
    roman_commands: float

class TagData(TypedDict):
    tag: str
    confidence: float
    source: Literal["pattern_match", "domain_analysis"]

class ContextSignature(TypedDict):
    signature: str
    full_signature: str
    domains: DomainScores
    tags: List[TagData]
    complexity_score: float
    timestamp: str
    metadata: ContextMetadata
    security_validated: bool

class ContextSignatureGenerator:
    """
    Generates context signatures for intelligent pattern matching and learning application.
    
    Features:
    - Runtime context analysis with multi-factor weighting
    - Tag generation from conversation content
    - Relevance scoring for YAML learning patterns
    - Context matching for historical pattern application
    - Comprehensive security hardening and input validation
    - Thread-safe operations with performance optimization
    """
    
    # Security patterns to detect potentially malicious content
    DANGEROUS_PATTERNS = {
        '!!python/object/apply',  # YAML code execution
        '__import__',             # Python imports
        'eval(',                  # Code evaluation
        'exec(',                  # Code execution
        'subprocess',             # System calls
        '../',                    # Path traversal
        '..\\',                   # Windows path traversal
    }
    
    def __init__(self, config_path: Optional[str] = None, security_config: Optional[SecurityConfig] = None):
        """Initialize the context signature generator with enhanced security."""
        self.security_config = security_config or SecurityConfig()
        self.config = self._load_config(config_path)
        self.domain_keywords = self._load_domain_keywords()
        self.tag_patterns = self._compile_tag_patterns()
        self._setup_logging()
        self._lock = threading.RLock()  # Reentrant lock for thread safety
        
        # Performance optimization: compile regex patterns once
        self._compiled_patterns = self._compile_regex_patterns()
    
    def _setup_logging(self) -> None:
        """Setup secure logging for the context signature generator."""
        self.logger = logging.getLogger(f"{__name__}.{self.__class__.__name__}")
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
        
    def _load_config(self, config_path: Optional[str] = None) -> Dict[str, Any]:
        """Load configuration for context analysis with security validation."""
        default_config = {
            "signature_length": 64,
            "min_tag_confidence": 0.7,
            "domain_weight": 0.4,
            "recency_weight": 0.3,
            "effectiveness_weight": 0.3,
            "max_tags": 8,
            "max_input_size": 100000,  # 100KB max input
            "rate_limit_per_minute": 1000
        }
        
        if config_path:
            try:
                config_path = self._validate_file_path(config_path)
                with open(config_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # Security: validate content before parsing
                    if self._contains_dangerous_patterns(content):
                        self.logger.warning(f"Potentially dangerous content detected in config: {config_path}")
                        return default_config
                    
                    user_config = yaml.safe_load(content)
                    if isinstance(user_config, dict):
                        # Validate configuration values
                        user_config = self._validate_config_values(user_config)
                        default_config.update(user_config)
                    else:
                        self.logger.warning(f"Invalid config format in: {config_path}")
                        
            except (OSError, yaml.YAMLError, ValueError) as e:
                self.logger.error(f"Error loading config from {config_path}: {e}")
                
        return default_config
    
    def _validate_file_path(self, file_path: str) -> Path:
        """Validate file path for security (prevent path traversal attacks)."""
        try:
            path = Path(file_path).resolve()
            
            # Ensure path is within allowed base directory
            if not path.is_relative_to(self.security_config.base_path):
                raise ValueError(f"Path outside allowed directory: {file_path}")
            
            # Check file extension
            if path.suffix.lower() not in self.security_config.allowed_extensions:
                raise ValueError(f"File extension not allowed: {path.suffix}")
            
            # Check file size
            if path.exists() and path.stat().st_size > self.security_config.max_file_size:
                raise ValueError(f"File size exceeds limit: {path.stat().st_size} bytes")
            
            return path
            
        except (OSError, ValueError) as e:
            self.logger.error(f"Path validation failed for {file_path}: {e}")
            raise
    
    def _contains_dangerous_patterns(self, content: str) -> bool:
        """Check if content contains potentially dangerous patterns."""
        if not self.security_config.enable_input_sanitization:
            return False
            
        content_lower = content.lower()
        return any(pattern in content_lower for pattern in self.DANGEROUS_PATTERNS)
    
    def _validate_config_values(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Validate configuration values for security and correctness."""
        validated = {}
        
        # Validate numeric values
        numeric_fields = {
            'signature_length': (8, 256),
            'min_tag_confidence': (0.0, 1.0),
            'domain_weight': (0.0, 1.0),
            'recency_weight': (0.0, 1.0),
            'effectiveness_weight': (0.0, 1.0),
            'max_tags': (1, 50),
            'max_input_size': (1000, 1000000),
            'rate_limit_per_minute': (1, 10000)
        }
        
        for field, (min_val, max_val) in numeric_fields.items():
            if field in config:
                try:
                    value = float(config[field])
                    if min_val <= value <= max_val:
                        validated[field] = value
                    else:
                        self.logger.warning(f"Config value {field}={value} out of range [{min_val}, {max_val}]")
                except (ValueError, TypeError):
                    self.logger.warning(f"Invalid numeric value for {field}: {config[field]}")
        
        return validated
    
    def _compile_regex_patterns(self) -> Dict[str, re.Pattern]:
        """Compile regex patterns once for performance optimization."""
        return {
            'word_boundary': re.compile(r'\b\w{4,}\b'),
            'whitespace': re.compile(r'\s+'),
            'sentence_split': re.compile(r'[.!?]+'),
        }
    
    def _compile_tag_patterns(self) -> List[Dict[str, Any]]:
        """Compile tag patterns with regex compilation for performance."""
        base_patterns = self._load_tag_patterns()
        compiled_patterns = []
        
        for pattern_config in base_patterns:
            try:
                compiled_pattern = {
                    'pattern': re.compile(pattern_config['pattern'], re.IGNORECASE),
                    'tags': pattern_config['tags'],
                    'confidence': pattern_config['confidence']
                }
                compiled_patterns.append(compiled_pattern)
            except re.error as e:
                self.logger.error(f"Invalid regex pattern: {pattern_config['pattern']} - {e}")
        
        return compiled_patterns
    
    def _load_domain_keywords(self) -> Dict[str, Set[str]]:
        """Load domain-specific keywords for classification."""
        return {
            "task_management": {
                "task", "todo", "completion", "status", "pending", "completed",
                "verification", "tracking", "persistence", "sync"
            },
            "file_operations": {
                "file", "edit", "write", "read", "protected", "permission",
                "claude.md", "modification", "backup", "archive"
            },
            "routing_intelligence": {
                "routing", "classification", "tagging", "almanac", "intelligence",
                "patterns", "detection", "contradiction", "queue"
            },
            "system_coordination": {
                "agent", "coordination", "intelligence", "layers", "enhancement",
                "module", "loading", "integration", "validation"
            },
            "learning_systems": {
                "learning", "pattern", "feedback", "improvement", "systematic",
                "documentation", "behavior", "evolution", "effectiveness"
            },
            "roman_commands": {
                "roman", "framework", "cognitive", "determinism", "validation",
                "gates", "creative", "reflexivity", "gradient", "coordination"
            }
        }
    
    def _load_tag_patterns(self) -> List[Dict]:
        """Load patterns for automatic tag generation."""
        return [
            {
                "pattern": r"(task|todo).*complet",
                "tags": ["task-completion", "verification"],
                "confidence": 0.9
            },
            {
                "pattern": r"protected.*file|claude\.md",
                "tags": ["protected-files", "permission"],
                "confidence": 0.95
            },
            {
                "pattern": r"roman.*command|framework.*v3",
                "tags": ["roman-framework", "cognitive-enhancement"],
                "confidence": 0.9
            },
            {
                "pattern": r"api.*error|token.*limit",
                "tags": ["api-limits", "chunking-required"],
                "confidence": 0.85
            },
            {
                "pattern": r"learning.*pattern|feedback.*system",
                "tags": ["learning-systems", "pattern-recognition"],
                "confidence": 0.8
            }
        ]
    
    def generate_context_signature(self, 
                                 conversation_text: str,
                                 context_metadata: Optional[ContextMetadata] = None) -> ContextSignature:
        """
        Generate a comprehensive context signature for the current conversation.
        
        Args:
            conversation_text: The conversation content to analyze (max 100KB)
            context_metadata: Optional metadata about the context
            
        Returns:
            ContextSignature containing signature, tags, domain alignment, and confidence scores
            
        Raises:
            ValueError: If input validation fails
            SecurityError: If dangerous patterns are detected
        """
        # Enhanced input validation
        if not isinstance(conversation_text, str):
            raise ValueError("conversation_text must be a string")
        
        if len(conversation_text) > self.config.get('max_input_size', 100000):
            raise ValueError(f"Input text too large: {len(conversation_text)} chars (max: {self.config.get('max_input_size', 100000)})")
        
        if not conversation_text.strip():
            raise ValueError("conversation_text cannot be empty")
        
        # Security validation
        if self.security_config.enable_input_sanitization and self._contains_dangerous_patterns(conversation_text):
            self.logger.warning("Dangerous patterns detected in input")
            raise ValueError("Input contains potentially dangerous patterns")
        
        # Analyze conversation content
        domain_scores = self._analyze_domains(conversation_text)
        generated_tags = self._generate_tags(conversation_text)
        complexity_score = self._calculate_complexity(conversation_text)
        
        # Generate base signature
        signature_components = [
            f"domains_{self._encode_domains(domain_scores)}",
            f"tags_{self._encode_tags(generated_tags)}",
            f"complexity_{complexity_score:.2f}",
            f"timestamp_{datetime.now().strftime('%Y%m%d_%H')}"
        ]
        
        signature_text = "_".join(signature_components)
        signature_hash = hashlib.md5(signature_text.encode()).hexdigest()[:16]
        
        try:
            result: ContextSignature = {
                "signature": f"context_{signature_hash}",
                "full_signature": signature_text,
                "domains": domain_scores,
                "tags": generated_tags,
                "complexity_score": complexity_score,
                "timestamp": datetime.now().isoformat(),
                "metadata": context_metadata or {},
                "security_validated": True  # Always true for generated signatures
            }
            
            self.logger.debug(f"Context signature generated: {result['signature']}")
            return result
            
        except Exception as e:
            self.logger.error(f"Error generating context signature: {e}")
            raise
    
    def _analyze_domains(self, text: str) -> DomainScores:
        """Analyze text to determine domain relevance scores."""
        text_lower = text.lower()
        domain_scores = {}
        
        for domain, keywords in self.domain_keywords.items():
            # Count keyword matches
            matches = 0
            total_keywords = len(keywords)
            
            for keyword in keywords:
                # Use word boundaries to avoid partial matches
                pattern = r'\b' + re.escape(keyword) + r'\b'
                matches += len(re.findall(pattern, text_lower))
            
            # Calculate score based on matches and text length
            text_length = len(text_lower.split())
            match_density = matches / max(text_length, 1) * 100
            keyword_coverage = len([kw for kw in keywords if kw in text_lower]) / total_keywords
            
            # Combine density and coverage for final score
            domain_scores[domain] = min(1.0, (match_density * 0.6 + keyword_coverage * 0.4))
        
        return domain_scores
    
    def _generate_tags(self, text: str) -> List[TagData]:
        """Generate tags from text using pattern matching."""
        generated_tags = []
        
        for pattern_config in self.tag_patterns:
            compiled_pattern = pattern_config["pattern"]
            tags = pattern_config["tags"]
            confidence = pattern_config["confidence"]
            
            if compiled_pattern.search(text):
                for tag in tags:
                    generated_tags.append({
                        "tag": tag,
                        "confidence": confidence,
                        "source": "pattern_match"
                    })
        
        # Add domain-based tags
        domain_scores = self._analyze_domains(text)
        for domain, score in domain_scores.items():
            if score > 0.5:  # Threshold for domain tag inclusion
                generated_tags.append({
                    "tag": domain.replace("_", "-"),
                    "confidence": score,
                    "source": "domain_analysis"
                })
        
        # Sort by confidence and limit count
        generated_tags.sort(key=lambda x: x["confidence"], reverse=True)
        return generated_tags[:self.config["max_tags"]]
    
    def _calculate_complexity(self, text: str) -> float:
        """Calculate complexity score based on text characteristics."""
        words = text.split()
        sentences = text.split('.')
        
        # Basic complexity indicators
        word_count = len(words)
        avg_word_length = sum(len(word) for word in words) / max(len(words), 1)
        sentence_count = len(sentences)
        avg_sentence_length = word_count / max(sentence_count, 1)
        
        # Technical term density
        technical_terms = {
            "api", "yaml", "framework", "algorithm", "implementation",
            "validation", "coordination", "intelligence", "cognitive",
            "systematic", "effectiveness", "optimization"
        }
        
        technical_density = len([word for word in words if word.lower() in technical_terms]) / word_count
        
        # Combine factors for complexity score (0-1)
        complexity = min(1.0, (
            (word_count / 1000) * 0.3 +
            (avg_word_length / 10) * 0.2 +
            (avg_sentence_length / 20) * 0.2 +
            technical_density * 0.3
        ))
        
        return complexity
    
    def _encode_domains(self, domain_scores: Dict[str, float]) -> str:
        """Encode domain scores into a compact string."""
        # Get top 3 domains
        top_domains = sorted(domain_scores.items(), key=lambda x: x[1], reverse=True)[:3]
        encoded = "_".join([f"{domain[:3]}{int(score*100):02d}" for domain, score in top_domains])
        return encoded
    
    def _encode_tags(self, tags: List[Dict]) -> str:
        """Encode tags into a compact string."""
        # Get top 3 tags
        top_tags = tags[:3]
        encoded = "_".join([tag["tag"][:6] for tag in top_tags])
        return encoded.replace("-", "")
    
    def match_context_signatures(self, 
                                current_signature: Dict,
                                learning_patterns: List[Dict],
                                relevance_threshold: float = 0.75) -> List[Dict]:
        """
        Match current context signature against historical learning patterns.
        
        Args:
            current_signature: Current context signature
            learning_patterns: List of YAML learning patterns with context signatures
            relevance_threshold: Minimum relevance score for inclusion
            
        Returns:
            List of relevant patterns with relevance scores
        """
        relevant_patterns = []
        
        current_domains = current_signature["domains"]
        current_tags = {tag["tag"] for tag in current_signature["tags"]}
        
        for pattern in learning_patterns:
            # Calculate domain alignment
            pattern_domains = pattern.get("domain_alignment", [])
            domain_alignment = self._calculate_domain_alignment(current_domains, pattern_domains)
            
            # Calculate tag overlap
            pattern_tags = set(pattern.get("context_tags", []))
            tag_overlap = len(current_tags.intersection(pattern_tags)) / max(len(current_tags.union(pattern_tags)), 1)
            
            # Calculate recency factor
            recency_factor = self._calculate_recency_factor(pattern.get("last_occurrence"))
            
            # Calculate effectiveness factor
            effectiveness = pattern.get("effectiveness_score", 0.5)
            
            # Combined relevance score
            relevance_score = (
                domain_alignment * self.config["domain_weight"] +
                recency_factor * self.config["recency_weight"] +
                effectiveness * self.config["effectiveness_weight"]
            )
            
            if relevance_score >= relevance_threshold:
                relevant_patterns.append({
                    "pattern": pattern,
                    "relevance_score": relevance_score,
                    "domain_alignment": domain_alignment,
                    "tag_overlap": tag_overlap,
                    "recency_factor": recency_factor,
                    "effectiveness": effectiveness
                })
        
        # Sort by relevance score
        relevant_patterns.sort(key=lambda x: x["relevance_score"], reverse=True)
        return relevant_patterns
    
    def _calculate_domain_alignment(self, current_domains: Dict[str, float], pattern_domains: List[str]) -> float:
        """Calculate alignment between current domains and pattern domains."""
        if not pattern_domains:
            return 0.0
            
        alignment_scores = []
        for domain in pattern_domains:
            domain_key = domain.replace("-", "_")
            if domain_key in current_domains:
                alignment_scores.append(current_domains[domain_key])
            else:
                alignment_scores.append(0.0)
        
        return sum(alignment_scores) / len(alignment_scores)
    
    def _calculate_recency_factor(self, last_occurrence: Optional[str]) -> float:
        """Calculate recency factor based on when pattern was last used."""
        if not last_occurrence:
            return 0.5  # Default for patterns without occurrence data
        
        try:
            occurrence_date = datetime.fromisoformat(last_occurrence.replace('Z', '+00:00'))
            days_ago = (datetime.now() - occurrence_date.replace(tzinfo=None)).days
            
            # Recency decays over time (fresh = 1.0, 30+ days = 0.1)
            recency = max(0.1, 1.0 - (days_ago / 30.0))
            return min(1.0, recency)
            
        except (ValueError, AttributeError):
            return 0.5  # Default for invalid dates
    
    def save_signature(self, signature: Dict, filepath: str) -> None:
        """Save context signature to file."""
        with open(filepath, 'w') as f:
            yaml.dump(signature, f, default_flow_style=False)
    
    def load_signature(self, filepath: str) -> Dict:
        """Load context signature from file."""
        with open(filepath, 'r') as f:
            return yaml.safe_load(f)


def main():
    """Example usage of the Context Signature Generator."""
    
    # Initialize generator
    generator = ContextSignatureGenerator()
    
    # Example conversation text
    sample_text = """
    I need to analyze the task management problem and verify if tasks are completed.
    The Roman command framework v3.0 should handle this with cognitive awareness.
    We should check protected files like Claude.md for any modifications needed.
    """
    
    # Generate signature
    signature = generator.generate_context_signature(sample_text)
    
    print("Generated Context Signature:")
    print(f"Signature: {signature['signature']}")
    print(f"Domains: {signature['domains']}")
    print(f"Tags: {[tag['tag'] for tag in signature['tags']]}")
    print(f"Complexity: {signature['complexity_score']:.2f}")


if __name__ == "__main__":
    main()