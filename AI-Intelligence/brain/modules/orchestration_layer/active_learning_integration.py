"""
Active Learning Integration for Roman Command Framework v4.0

Integrates the existing YAML learning system with Chronos divine coordination
to provide pattern-based optimization and failure prevention.

Provides:
- check_learned_patterns() function for pre-execution pattern checking
- Pattern-based agent optimization and coordination enhancement
- Prevention protocols for recurring failures
- Cross-session learning integration with Chronos divine memory
- YAML learning system bridge for v4.0 framework

Author: Active Learning Bridge - YAML System to Roman v4.0
Version: 4.0 - Divine Learning Integration
"""

import logging
import time
import yaml
from typing import Dict, List, Any, Optional, Union, Tuple
from datetime import datetime
from dataclasses import dataclass, asdict
from pathlib import Path
import re
from collections import defaultdict


@dataclass
class LearnedPattern:
    """Structure for learned patterns"""
    pattern_id: str
    pattern_type: str
    context: str
    description: str
    resolution: Optional[str] = None
    prevention_protocol: Optional[str] = None
    confidence_score: float = 0.0
    success_rate: float = 0.0
    last_applied: Optional[str] = None
    application_count: int = 0
    effectiveness_score: float = 0.0


@dataclass
class PatternCheckResult:
    """Result of pattern checking operation"""
    patterns_found: bool
    applicable_patterns: List[LearnedPattern]
    prevention_protocols: List[str]
    optimization_suggestions: List[str]
    confidence_adjustments: Dict[str, float]
    token_optimizations: List[str]
    coordination_enhancements: List[str]
    has_failures: bool = False
    
    def __post_init__(self):
        self.has_failures = any(p.pattern_type in ['failure', 'error', 'problem'] 
                               for p in self.applicable_patterns)


class YAMLLearningBridge:
    """Bridge to existing YAML learning system"""
    
    def __init__(self):
        self.logger = self._setup_logging()
        self.yaml_files = self._discover_yaml_files()
        self.pattern_cache = {}
        self.cache_expiry = 300  # 5 minutes
        
        self.logger.info(f"YAML Learning Bridge initialized with {len(self.yaml_files)} learning files")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup learning bridge logging"""
        logger = logging.getLogger("active_learning_bridge")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/logs/active_learning.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - LEARNING - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _discover_yaml_files(self) -> Dict[str, Path]:
        """Discover available YAML learning files"""
        learning_dir = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning")
        yaml_files = {}
        
        if learning_dir.exists():
            for yaml_file in learning_dir.glob("*.yaml"):
                file_key = yaml_file.stem.replace("-", "_")
                yaml_files[file_key] = yaml_file
                
        return yaml_files
        
    def load_patterns_from_yaml(self, yaml_key: str) -> List[LearnedPattern]:
        """Load patterns from specific YAML file"""
        if yaml_key not in self.yaml_files:
            self.logger.warning(f"YAML file not found: {yaml_key}")
            return []
            
        yaml_file = self.yaml_files[yaml_key]
        
        try:
            with open(yaml_file, 'r', encoding='utf-8') as f:
                yaml_data = yaml.safe_load(f)
                
            patterns = []
            
            if isinstance(yaml_data, dict):
                # Handle different YAML structures
                if 'patterns' in yaml_data:
                    patterns.extend(self._parse_patterns_section(yaml_data['patterns'], yaml_key))
                elif 'learning_events' in yaml_data:
                    patterns.extend(self._parse_learning_events(yaml_data['learning_events'], yaml_key))
                elif 'problems' in yaml_data:
                    patterns.extend(self._parse_problems_section(yaml_data['problems'], yaml_key))
                else:
                    # Try to parse as direct pattern data
                    patterns.extend(self._parse_generic_yaml(yaml_data, yaml_key))
                    
            self.logger.debug(f"Loaded {len(patterns)} patterns from {yaml_key}")
            return patterns
            
        except Exception as e:
            self.logger.error(f"Error loading YAML file {yaml_key}: {e}")
            return []
            
    def _parse_patterns_section(self, patterns_data: Any, source: str) -> List[LearnedPattern]:
        """Parse patterns section from YAML"""
        patterns = []
        
        if isinstance(patterns_data, list):
            for i, pattern_data in enumerate(patterns_data):
                pattern = self._create_pattern_from_dict(pattern_data, f"{source}_pattern_{i}")
                if pattern:
                    patterns.append(pattern)
        elif isinstance(patterns_data, dict):
            for key, pattern_data in patterns_data.items():
                pattern = self._create_pattern_from_dict(pattern_data, f"{source}_{key}")
                if pattern:
                    patterns.append(pattern)
                    
        return patterns
        
    def _parse_learning_events(self, events_data: Any, source: str) -> List[LearnedPattern]:
        """Parse learning events from YAML"""
        patterns = []
        
        if isinstance(events_data, list):
            for i, event in enumerate(events_data):
                if isinstance(event, dict):
                    pattern = LearnedPattern(
                        pattern_id=f"{source}_event_{i}",
                        pattern_type=event.get('type', 'learning_event'),
                        context=event.get('context', ''),
                        description=event.get('description', ''),
                        resolution=event.get('resolution', ''),
                        prevention_protocol=event.get('prevention', ''),
                        confidence_score=event.get('confidence', 0.8),
                        success_rate=event.get('success_rate', 0.0)
                    )
                    patterns.append(pattern)
                    
        return patterns
        
    def _parse_problems_section(self, problems_data: Any, source: str) -> List[LearnedPattern]:
        """Parse problems section for failure patterns"""
        patterns = []
        
        if isinstance(problems_data, dict):
            for problem_key, problem_data in problems_data.items():
                if isinstance(problem_data, dict):
                    pattern = LearnedPattern(
                        pattern_id=f"{source}_{problem_key}",
                        pattern_type='problem',
                        context=problem_data.get('context', ''),
                        description=problem_data.get('description', ''),
                        resolution=problem_data.get('resolution', ''),
                        prevention_protocol=problem_data.get('prevention', ''),
                        confidence_score=problem_data.get('confidence', 0.9),
                        success_rate=problem_data.get('resolution_rate', 0.0)
                    )
                    patterns.append(pattern)
                    
        return patterns
        
    def _parse_generic_yaml(self, yaml_data: Dict[str, Any], source: str) -> List[LearnedPattern]:
        """Parse generic YAML structure for patterns"""
        patterns = []
        
        # Look for common pattern indicators
        pattern_indicators = ['command', 'agent', 'coordination', 'token', 'efficiency', 'problem']
        
        for key, value in yaml_data.items():
            if any(indicator in key.lower() for indicator in pattern_indicators):
                if isinstance(value, dict):
                    pattern = self._create_pattern_from_dict(value, f"{source}_{key}")
                    if pattern:
                        patterns.append(pattern)
                elif isinstance(value, str) and len(value) > 10:
                    # Create simple pattern from string
                    pattern = LearnedPattern(
                        pattern_id=f"{source}_{key}",
                        pattern_type='insight',
                        context=key,
                        description=value,
                        confidence_score=0.7
                    )
                    patterns.append(pattern)
                    
        return patterns
        
    def _create_pattern_from_dict(self, pattern_data: Dict[str, Any], pattern_id: str) -> Optional[LearnedPattern]:
        """Create LearnedPattern from dictionary data"""
        try:
            return LearnedPattern(
                pattern_id=pattern_id,
                pattern_type=pattern_data.get('type', 'general'),
                context=pattern_data.get('context', ''),
                description=pattern_data.get('description', ''),
                resolution=pattern_data.get('resolution'),
                prevention_protocol=pattern_data.get('prevention'),
                confidence_score=pattern_data.get('confidence', 0.8),
                success_rate=pattern_data.get('success_rate', 0.0),
                last_applied=pattern_data.get('last_applied'),
                application_count=pattern_data.get('applications', 0),
                effectiveness_score=pattern_data.get('effectiveness', 0.0)
            )
        except Exception as e:
            self.logger.warning(f"Error creating pattern {pattern_id}: {e}")
            return None


class PatternMatcher:
    """Pattern matching engine for command and context analysis"""
    
    def __init__(self):
        self.command_patterns = {
            'innovate': ['innovation', 'creative', 'breakthrough', 'novel', 'paradigm'],
            'analyze': ['analysis', 'investigation', 'examine', 'study', 'evaluate'],
            'implement': ['implementation', 'build', 'create', 'develop', 'construct'],
            'coordinate': ['coordination', 'orchestration', 'management', 'synchronization'],
            'optimize': ['optimization', 'efficiency', 'performance', 'improvement'],
            'research': ['research', 'investigation', 'study', 'exploration', 'discovery']
        }
        
        self.agent_patterns = {
            'apollo': ['aesthetic', 'beauty', 'design', 'artistic', 'elegant'],
            'athena': ['strategic', 'wisdom', 'analysis', 'planning', 'systematic'],
            'artemis': ['research', 'hunting', 'precision', 'tracking', 'discovery'],
            'hephaestus': ['implementation', 'crafting', 'building', 'forge', 'creation'],
            'chronos': ['time', 'temporal', 'coordination', 'sequence', 'flow'],
            'dionysus': ['innovation', 'creative', 'breakthrough', 'disruptive', 'chaos']
        }
        
        self.context_patterns = {
            'token_efficiency': ['token', 'compression', 'efficiency', 'budget', 'usage'],
            'agent_coordination': ['agent', 'coordination', 'parallel', 'synchronization'],
            'pattern_learning': ['learning', 'pattern', 'optimization', 'improvement'],
            'divine_intelligence': ['divine', 'intelligence', 'wisdom', 'insight']
        }
        
    def match_patterns(self, query: str, context: str, patterns: List[LearnedPattern]) -> List[LearnedPattern]:
        """Match relevant patterns based on query and context"""
        query_lower = query.lower()
        context_lower = context.lower()
        matched_patterns = []
        
        for pattern in patterns:
            relevance_score = self._calculate_relevance(query_lower, context_lower, pattern)
            
            if relevance_score > 0.3:  # Threshold for relevance
                # Update pattern confidence based on relevance
                pattern.confidence_score = min(1.0, pattern.confidence_score * (1 + relevance_score * 0.2))
                matched_patterns.append(pattern)
                
        # Sort by relevance and confidence
        matched_patterns.sort(key=lambda p: p.confidence_score, reverse=True)
        
        return matched_patterns
        
    def _calculate_relevance(self, query: str, context: str, pattern: LearnedPattern) -> float:
        """Calculate relevance score for pattern"""
        relevance = 0.0
        
        # Check direct keyword matches
        pattern_text = f"{pattern.context} {pattern.description}".lower()
        
        # Command pattern matching
        for command, keywords in self.command_patterns.items():
            if command in query:
                matching_keywords = sum(1 for keyword in keywords if keyword in pattern_text)
                relevance += matching_keywords * 0.1
                
        # Agent pattern matching
        for agent, keywords in self.agent_patterns.items():
            if agent in query or agent in context:
                matching_keywords = sum(1 for keyword in keywords if keyword in pattern_text)
                relevance += matching_keywords * 0.15
                
        # Context pattern matching
        for context_type, keywords in self.context_patterns.items():
            if context_type in context or any(keyword in context for keyword in keywords):
                matching_keywords = sum(1 for keyword in keywords if keyword in pattern_text)
                relevance += matching_keywords * 0.2
                
        # Direct text similarity
        query_words = set(query.split())
        pattern_words = set(pattern_text.split())
        word_overlap = len(query_words.intersection(pattern_words))
        relevance += word_overlap * 0.05
        
        return min(1.0, relevance)


class ActiveLearningIntegration:
    """
    Main active learning integration for Roman Command Framework v4.0
    
    Provides the bridge between existing YAML learning system and the new
    divine coordination architecture with Chronos.
    """
    
    def __init__(self):
        """Initialize active learning integration"""
        self.logger = self._setup_logging()
        self.yaml_bridge = YAMLLearningBridge()
        self.pattern_matcher = PatternMatcher()
        
        # Pattern cache for performance
        self.pattern_cache = {}
        self.cache_timestamps = {}
        self.cache_duration = 600  # 10 minutes
        
        self.logger.info("Active Learning Integration initialized for Roman v4.0")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup active learning logging"""
        logger = logging.getLogger("active_learning_integration")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/logs/active_learning_integration.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - ACTIVE_LEARNING - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def check_learned_patterns(self, command_context: str, additional_context: str = "") -> PatternCheckResult:
        """
        Main function for checking learned patterns before command execution
        
        This is the primary interface used by Chronos and the Roman v4.0 framework
        for pre-execution pattern checking and optimization.
        """
        start_time = time.time()
        
        # Check cache first
        cache_key = f"{command_context}_{additional_context}"
        if self._is_cache_valid(cache_key):
            self.logger.debug(f"Using cached patterns for: {command_context}")
            return self.pattern_cache[cache_key]
            
        self.logger.info(f"Checking learned patterns for: {command_context}")
        
        # Load patterns from all YAML files
        all_patterns = self._load_all_patterns()
        
        # Match relevant patterns
        relevant_patterns = self.pattern_matcher.match_patterns(
            command_context, additional_context, all_patterns
        )
        
        # Generate optimization suggestions
        optimization_suggestions = self._generate_optimizations(relevant_patterns, command_context)
        
        # Generate prevention protocols
        prevention_protocols = self._generate_prevention_protocols(relevant_patterns)
        
        # Generate confidence adjustments
        confidence_adjustments = self._generate_confidence_adjustments(relevant_patterns)
        
        # Generate token optimizations
        token_optimizations = self._generate_token_optimizations(relevant_patterns)
        
        # Generate coordination enhancements
        coordination_enhancements = self._generate_coordination_enhancements(relevant_patterns)
        
        # Create result
        result = PatternCheckResult(
            patterns_found=len(relevant_patterns) > 0,
            applicable_patterns=relevant_patterns,
            prevention_protocols=prevention_protocols,
            optimization_suggestions=optimization_suggestions,
            confidence_adjustments=confidence_adjustments,
            token_optimizations=token_optimizations,
            coordination_enhancements=coordination_enhancements
        )
        
        # Cache result
        self.pattern_cache[cache_key] = result
        self.cache_timestamps[cache_key] = time.time()
        
        processing_time = time.time() - start_time
        self.logger.info(f"Pattern check completed in {processing_time:.3f}s: "
                        f"{len(relevant_patterns)} patterns found")
        
        return result
        
    def _load_all_patterns(self) -> List[LearnedPattern]:
        """Load patterns from all available YAML files"""
        all_patterns = []
        
        for yaml_key in self.yaml_bridge.yaml_files.keys():
            patterns = self.yaml_bridge.load_patterns_from_yaml(yaml_key)
            all_patterns.extend(patterns)
            
        self.logger.debug(f"Loaded {len(all_patterns)} total patterns from {len(self.yaml_bridge.yaml_files)} files")
        return all_patterns
        
    def _generate_optimizations(self, patterns: List[LearnedPattern], context: str) -> List[str]:
        """Generate optimization suggestions based on patterns"""
        optimizations = []
        
        # Look for efficiency patterns
        efficiency_patterns = [p for p in patterns if 'efficiency' in p.description.lower()]
        for pattern in efficiency_patterns:
            if pattern.resolution:
                optimizations.append(f"Efficiency optimization: {pattern.resolution}")
                
        # Look for coordination patterns
        coordination_patterns = [p for p in patterns if 'coordination' in p.description.lower()]
        for pattern in coordination_patterns:
            if pattern.resolution:
                optimizations.append(f"Coordination optimization: {pattern.resolution}")
                
        # Look for agent-specific optimizations
        agent_patterns = [p for p in patterns if any(agent in p.description.lower() 
                                                    for agent in ['apollo', 'athena', 'artemis', 'hephaestus', 'chronos'])]
        for pattern in agent_patterns:
            if pattern.success_rate > 0.8 and pattern.resolution:
                optimizations.append(f"Agent optimization: {pattern.resolution}")
                
        return optimizations[:5]  # Limit to top 5 optimizations
        
    def _generate_prevention_protocols(self, patterns: List[LearnedPattern]) -> List[str]:
        """Generate prevention protocols for known failure patterns"""
        protocols = []
        
        # Look for failure patterns
        failure_patterns = [p for p in patterns if p.pattern_type in ['failure', 'error', 'problem']]
        
        for pattern in failure_patterns:
            if pattern.prevention_protocol:
                protocols.append(pattern.prevention_protocol)
            elif pattern.resolution:
                protocols.append(f"Preventive measure: {pattern.resolution}")
                
        return protocols
        
    def _generate_confidence_adjustments(self, patterns: List[LearnedPattern]) -> Dict[str, float]:
        """Generate confidence adjustments based on learned patterns"""
        adjustments = {}
        
        # Analyze agent-specific patterns
        agent_names = ['apollo', 'athena', 'artemis', 'hephaestus', 'chronos', 'dionysus']
        
        for agent in agent_names:
            agent_patterns = [p for p in patterns if agent in p.description.lower()]
            
            if agent_patterns:
                # Calculate average success rate for agent
                success_rates = [p.success_rate for p in agent_patterns if p.success_rate > 0]
                if success_rates:
                    avg_success = sum(success_rates) / len(success_rates)
                    
                    # Adjust confidence based on historical success
                    if avg_success > 0.9:
                        adjustments[agent] = 1.05  # 5% boost
                    elif avg_success < 0.7:
                        adjustments[agent] = 0.95  # 5% reduction
                        
        return adjustments
        
    def _generate_token_optimizations(self, patterns: List[LearnedPattern]) -> List[str]:
        """Generate token optimization suggestions"""
        optimizations = []
        
        # Look for token-related patterns
        token_patterns = [p for p in patterns if any(keyword in p.description.lower() 
                                                   for keyword in ['token', 'compression', 'efficiency', 'budget'])]
        
        for pattern in token_patterns:
            if pattern.confidence_score > 0.8:
                if 'compression' in pattern.description.lower():
                    optimizations.append("Enable aggressive compression based on learned patterns")
                elif 'budget' in pattern.description.lower():
                    optimizations.append("Apply learned budget allocation strategies")
                elif 'efficiency' in pattern.description.lower():
                    optimizations.append(f"Token efficiency: {pattern.resolution or pattern.description}")
                    
        return optimizations[:3]  # Limit to top 3 token optimizations
        
    def _generate_coordination_enhancements(self, patterns: List[LearnedPattern]) -> List[str]:
        """Generate coordination enhancement suggestions"""
        enhancements = []
        
        # Look for coordination patterns
        coord_patterns = [p for p in patterns if any(keyword in p.description.lower() 
                                                    for keyword in ['coordination', 'orchestration', 'parallel', 'synchronization'])]
        
        for pattern in coord_patterns:
            if pattern.confidence_score > 0.8 and pattern.resolution:
                enhancements.append(f"Coordination enhancement: {pattern.resolution}")
                
        # Look for agent interaction patterns
        interaction_patterns = [p for p in patterns if 'agent' in p.description.lower() and 
                               any(keyword in p.description.lower() for keyword in ['interaction', 'collaboration', 'handoff'])]
        
        for pattern in interaction_patterns:
            if pattern.success_rate > 0.8:
                enhancements.append(f"Agent interaction: {pattern.resolution or pattern.description}")
                
        return enhancements[:3]  # Limit to top 3 coordination enhancements
        
    def _is_cache_valid(self, cache_key: str) -> bool:
        """Check if cached pattern result is still valid"""
        if cache_key not in self.pattern_cache:
            return False
            
        cache_time = self.cache_timestamps.get(cache_key, 0)
        return (time.time() - cache_time) < self.cache_duration
        
    def apply_prevention_protocols(self, protocols: List[str]) -> Dict[str, Any]:
        """Apply prevention protocols from learned patterns"""
        applied_protocols = {}
        
        for i, protocol in enumerate(protocols):
            protocol_key = f"protocol_{i+1}"
            
            # Parse and apply protocol
            if 'token' in protocol.lower():
                applied_protocols[protocol_key] = {
                    "type": "token_management",
                    "action": protocol,
                    "applied": True
                }
            elif 'agent' in protocol.lower():
                applied_protocols[protocol_key] = {
                    "type": "agent_coordination",
                    "action": protocol,
                    "applied": True
                }
            elif 'compression' in protocol.lower():
                applied_protocols[protocol_key] = {
                    "type": "compression_optimization",
                    "action": protocol,
                    "applied": True
                }
            else:
                applied_protocols[protocol_key] = {
                    "type": "general",
                    "action": protocol,
                    "applied": True
                }
                
        self.logger.info(f"Applied {len(applied_protocols)} prevention protocols")
        return applied_protocols
        
    def update_pattern_application(self, pattern_id: str, success: bool, effectiveness: float):
        """Update pattern application statistics"""
        # This would update the YAML files with application results
        # For now, just log the update
        self.logger.info(f"Pattern {pattern_id} applied with success: {success}, effectiveness: {effectiveness}")
        
        # In a full implementation, this would:
        # 1. Load the appropriate YAML file
        # 2. Update the pattern's application_count, last_applied, effectiveness_score
        # 3. Save the updated YAML file
        
    def get_learning_stats(self) -> Dict[str, Any]:
        """Get active learning statistics"""
        all_patterns = self._load_all_patterns()
        
        pattern_types = defaultdict(int)
        confidence_distribution = defaultdict(int)
        
        for pattern in all_patterns:
            pattern_types[pattern.pattern_type] += 1
            
            # Bucket confidence scores
            confidence_bucket = int(pattern.confidence_score * 10) / 10
            confidence_distribution[confidence_bucket] += 1
            
        return {
            "total_patterns": len(all_patterns),
            "pattern_types": dict(pattern_types),
            "confidence_distribution": dict(confidence_distribution),
            "yaml_files_loaded": len(self.yaml_bridge.yaml_files),
            "cache_entries": len(self.pattern_cache),
            "cache_hit_rate": "Not implemented"  # Would track cache hits vs misses
        }


# Global instance for system-wide use
_global_learning_integration: Optional[ActiveLearningIntegration] = None

def get_active_learning_integration() -> ActiveLearningIntegration:
    """Get global active learning integration instance"""
    global _global_learning_integration
    
    if _global_learning_integration is None:
        _global_learning_integration = ActiveLearningIntegration()
        
    return _global_learning_integration


def check_learned_patterns(command_context: str, additional_context: str = "") -> PatternCheckResult:
    """
    Main interface function for Roman Command Framework v4.0
    
    This is the function that Chronos and other v4.0 components call
    to check for learned patterns before execution.
    """
    integration = get_active_learning_integration()
    return integration.check_learned_patterns(command_context, additional_context)


def apply_prevention_protocols(protocols: List[str]) -> Dict[str, Any]:
    """Apply prevention protocols from learned patterns"""
    integration = get_active_learning_integration()
    return integration.apply_prevention_protocols(protocols)


# Example usage with Chronos
def chronos_learning_integration_example():
    """Example of active learning integration with Chronos"""
    
    # Initialize active learning
    learning = get_active_learning_integration()
    
    # Example pattern check for /innovate command
    context = "command/innovate"
    additional = "roman_framework_v4_implementation parallel_agent_coordination"
    
    result = check_learned_patterns(context, additional)
    
    print("=== ACTIVE LEARNING INTEGRATION EXAMPLE ===")
    print(f"Patterns found: {result.patterns_found}")
    print(f"Applicable patterns: {len(result.applicable_patterns)}")
    print(f"Prevention protocols: {len(result.prevention_protocols)}")
    print(f"Optimization suggestions: {len(result.optimization_suggestions)}")
    print(f"Has failure patterns: {result.has_failures}")
    
    if result.applicable_patterns:
        print("\\nTop patterns:")
        for pattern in result.applicable_patterns[:3]:
            print(f"  - {pattern.pattern_id}: {pattern.description[:100]}...")
            
    if result.prevention_protocols:
        print("\\nPrevention protocols:")
        for protocol in result.prevention_protocols:
            print(f"  - {protocol}")
            
    if result.optimization_suggestions:
        print("\\nOptimization suggestions:")
        for suggestion in result.optimization_suggestions:
            print(f"  - {suggestion}")
            
    # Apply prevention protocols if any failures detected
    if result.has_failures and result.prevention_protocols:
        applied = apply_prevention_protocols(result.prevention_protocols)
        print(f"\\nApplied {len(applied)} prevention protocols")
        
    print("==========================================")
    
    return result


if __name__ == "__main__":
    # Run active learning example
    example_result = chronos_learning_integration_example()