"""
Roman Model Selector - Intelligent OpenRouter Model Selection for AAI

This module implements proper model selection based on task type and specialization,
replacing the hardcoded gpt-4o-mini approach with intelligent routing.

Author: AAI Enhanced Implementation
Version: 1.0
Created: 2025-01-23
"""

import os
import logging
import requests
import time
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from pathlib import Path

# Import AAI configuration
try:
    import sys
    # Use configurable paths
    from roman_config import get_path_config, get_database_config
    path_config = get_path_config()
    sys.path.append(os.path.join(path_config.base_path, 'agents/r1_reasoning'))
    from config import R1ReasoningConfig
    CONFIG_AVAILABLE = True
except ImportError:
    CONFIG_AVAILABLE = False
    print("⚠️ R1 config not available, using fallback model configuration")


@dataclass
class ModelSpecification:
    """Model specification with performance characteristics"""
    model_name: str
    provider: str
    specialization: str
    context_window: int
    cost_per_token: float
    reasoning_capability: str
    speed_tier: str
    confidence_threshold: float


class RomanModelSelector:
    """
    Intelligent model selection for Roman Command System agents
    
    Routes different task types to optimal models based on:
    - Task complexity and type
    - Agent specialization 
    - Cost-performance requirements
    - Quality thresholds
    """
    
    def __init__(self):
        """Initialize model selector with AAI model catalog"""
        self.logger = self._setup_logging()
        self.model_catalog = self._initialize_model_catalog()
        self.selection_rules = self._create_selection_rules()
        self.model_availability_cache = {}  # Cache for model availability checks
        self.cache_ttl = 300  # 5 minutes TTL for availability cache
        
        self.logger.info(f"Model selector initialized with {len(self.model_catalog)} models")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for model selector"""
        logger = logging.getLogger("roman_model_selector")
        logger.setLevel(logging.INFO)
        
        # Use configurable log path
        from roman_config import get_roman_config
        config = get_roman_config()
        log_file = Path(config.get_log_file_path("roman_model_selection"))
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _initialize_model_catalog(self) -> Dict[str, ModelSpecification]:
        """Initialize catalog of available models with specifications"""
        
        catalog = {}
        
        # REASONING MODELS - For deep analysis and complex logic
        catalog["deepseek-r1"] = ModelSpecification(
            model_name="deepseek-ai/DeepSeek-R1-Distill-Qwen-32B",
            provider="deepseek",
            specialization="advanced_reasoning",
            context_window=32000,
            cost_per_token=0.00002,
            reasoning_capability="high",
            speed_tier="slow",
            confidence_threshold=0.90
        )
        
        catalog["claude-sonnet"] = ModelSpecification(
            model_name="anthropic/claude-3-5-sonnet-20241022",
            provider="anthropic",
            specialization="balanced_reasoning",
            context_window=200000,
            cost_per_token=0.00003,
            reasoning_capability="high",
            speed_tier="medium",
            confidence_threshold=0.95
        )
        
        # RESEARCH MODELS - For information gathering and synthesis
        catalog["llama-research"] = ModelSpecification(
            model_name="meta-llama/Llama-3.3-70B-Instruct",
            provider="meta",
            specialization="research_synthesis",
            context_window=128000,
            cost_per_token=0.000015,
            reasoning_capability="medium",
            speed_tier="medium",
            confidence_threshold=0.85
        )
        
        catalog["qwen-research"] = ModelSpecification(
            model_name="alibaba/qwen-2.5-72b-instruct",
            provider="alibaba",
            specialization="multilingual_research",
            context_window=32000,
            cost_per_token=0.00001,
            reasoning_capability="medium",
            speed_tier="fast",
            confidence_threshold=0.80
        )
        
        # IMPLEMENTATION MODELS - For code generation and technical tasks
        catalog["deepseek-coder"] = ModelSpecification(
            model_name="deepseek-ai/deepseek-coder-33b-instruct",
            provider="deepseek",
            specialization="code_generation",
            context_window=16000,
            cost_per_token=0.000012,
            reasoning_capability="medium",
            speed_tier="fast",
            confidence_threshold=0.85
        )
        
        catalog["codestral"] = ModelSpecification(
            model_name="mistralai/codestral-latest",
            provider="mistral",
            specialization="code_analysis",
            context_window=32000,
            cost_per_token=0.000008,
            reasoning_capability="medium",
            speed_tier="fast",
            confidence_threshold=0.80
        )
        
        # FAST MODELS - For simple tasks and batch processing
        catalog["gpt-4o-mini"] = ModelSpecification(
            model_name="openai/gpt-4o-mini",
            provider="openai",
            specialization="general_purpose",
            context_window=128000,
            cost_per_token=0.000005,
            reasoning_capability="low",
            speed_tier="fast",
            confidence_threshold=0.75
        )
        
        catalog["llama-fast"] = ModelSpecification(
            model_name="meta-llama/llama-3.2-11b-vision-instruct",
            provider="meta",
            specialization="quick_analysis",
            context_window=128000,
            cost_per_token=0.000003,
            reasoning_capability="low",
            speed_tier="very_fast",
            confidence_threshold=0.70
        )
        
        return catalog
        
    def _create_selection_rules(self) -> Dict[str, Dict[str, str]]:
        """Create intelligent selection rules for different scenarios"""
        
        return {
            # COMMAND-BASED SELECTION
            "analyze": {
                "architecture": "claude-sonnet",     # High reasoning for architecture analysis
                "security": "deepseek-r1",          # Advanced reasoning for security analysis  
                "performance": "llama-research",     # Research synthesis for performance analysis
                "quality": "codestral",             # Code analysis specialization
                "comprehensive": "claude-sonnet"    # Balanced high-quality analysis
            },
            
            "generate-prp": {
                "research": "llama-research",       # Research synthesis specialization
                "architecture": "claude-sonnet",    # Architectural planning
                "implementation": "deepseek-coder", # Implementation planning
                "comprehensive": "claude-sonnet"    # Balanced comprehensive planning
            },
            
            "implement": {
                "code_generation": "deepseek-coder", # Code generation specialization
                "api": "codestral",                  # API development
                "frontend": "gpt-4o-mini",          # Simple UI implementation
                "backend": "deepseek-coder",        # Complex backend logic
                "infrastructure": "claude-sonnet"   # Infrastructure reasoning
            },
            
            "test": {
                "unit": "gpt-4o-mini",              # Simple test generation
                "integration": "codestral",         # Code analysis for integration
                "security": "deepseek-r1",          # Security testing analysis
                "performance": "llama-research"     # Performance analysis
            },
            
            # AGENT-BASED SELECTION
            "foundational-rag-agent": "llama-research",
            "agentic-rag-knowledge-graph": "claude-sonnet", 
            "pydantic-ai-advanced-researcher": "llama-research",
            "r1-distill-rag": "deepseek-r1",
            "tech-stack-expert": "claude-sonnet",
            "genericsuite-app-maker-agent": "deepseek-coder",
            "pydantic-github-agent": "codestral"
        }
        
    def select_model_for_agent(
        self, 
        agent_name: str, 
        command_name: str,
        focus_tags: List[str] = None,
        quality_requirement: str = "standard",
        validate_availability: bool = True
    ) -> ModelSpecification:
        """
        Select optimal model for specific agent and task
        
        Args:
            agent_name: Name of the ottomator agent
            command_name: Command being executed
            focus_tags: Focus areas for the task
            quality_requirement: Quality level (fast, standard, high, premium)
            
        Returns:
            ModelSpecification: Optimal model for the task
        """
        
        # Start with agent-specific preference
        model_key = self.selection_rules.get(agent_name)
        
        # If no agent-specific rule, use command + focus combination
        if not model_key and command_name in self.selection_rules:
            command_rules = self.selection_rules[command_name]
            
            # Try to match focus tags to specialization
            if focus_tags:
                for tag in focus_tags:
                    clean_tag = tag.replace("#", "").lower()
                    if clean_tag in command_rules:
                        model_key = command_rules[clean_tag]
                        break
            
            # Fallback to command default
            if not model_key:
                model_key = command_rules.get("comprehensive", "gpt-4o-mini")
        
        # Final fallback
        if not model_key:
            model_key = "gpt-4o-mini"
            
        # Apply quality requirement adjustments
        model_key = self._adjust_for_quality_requirement(model_key, quality_requirement)
        
        model_spec = self.model_catalog.get(model_key, self.model_catalog["gpt-4o-mini"])
        
        # Validate model availability if requested
        if validate_availability:
            if not self.validate_model_availability(model_spec.model_name):
                self.logger.warning(f"Selected model {model_spec.model_name} not available, finding fallback")
                fallback_spec = self.get_available_fallback_model(model_spec)
                if fallback_spec:
                    model_spec = fallback_spec
                else:
                    # Final fallback to gpt-4o-mini if nothing else works
                    model_spec = self.model_catalog["gpt-4o-mini"]
                    self.logger.error(f"All fallbacks failed, using final fallback: {model_spec.model_name}")
        
        self.logger.info(f"Selected {model_spec.model_name} for agent {agent_name} "
                        f"(command: {command_name}, focus: {focus_tags}, quality: {quality_requirement})")
        
        return model_spec
        
    def _adjust_for_quality_requirement(self, model_key: str, quality_requirement: str) -> str:
        """Adjust model selection based on quality requirements"""
        
        adjustments = {
            "fast": {
                "deepseek-r1": "gpt-4o-mini",
                "claude-sonnet": "llama-research",
                "llama-research": "gpt-4o-mini"
            },
            "premium": {
                "gpt-4o-mini": "claude-sonnet",
                "llama-fast": "llama-research",
                "codestral": "claude-sonnet"
            }
        }
        
        if quality_requirement in adjustments:
            return adjustments[quality_requirement].get(model_key, model_key)
            
        return model_key
        
    def validate_model_availability(self, model_name: str, timeout: int = 10) -> bool:
        """
        Validate that a model is actually available in OpenRouter
        
        Args:
            model_name: OpenRouter model name (e.g., "deepseek-ai/deepseek-coder-33b-instruct")
            timeout: Request timeout in seconds
            
        Returns:
            bool: True if model is available and responsive
        """
        # Check cache first
        cache_key = f"{model_name}_{int(time.time() // self.cache_ttl)}"
        if cache_key in self.model_availability_cache:
            return self.model_availability_cache[cache_key]
        
        try:
            from roman_config import get_database_config
            db_config = get_database_config()
            openrouter_api_key = db_config.openrouter_api_key
            
            if not openrouter_api_key:
                self.logger.warning("OPENROUTER_API_KEY not configured - cannot validate model availability")
                return True  # Assume available if no API key to test
            
            # Test model availability with a minimal request
            headers = {
                "Authorization": f"Bearer {openrouter_api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/AAI-System",
                "X-Title": "AAI Roman Model Validation"
            }
            
            # Make a test completion request with minimal tokens
            test_payload = {
                "model": model_name,
                "messages": [{"role": "user", "content": "test"}],
                "max_tokens": 1,
                "temperature": 0.1
            }
            
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=test_payload,
                timeout=timeout
            )
            
            is_available = response.status_code == 200
            
            if not is_available:
                self.logger.warning(f"Model {model_name} availability check failed: {response.status_code} - {response.text[:200]}")
            else:
                self.logger.info(f"Model {model_name} availability confirmed")
            
            # Cache the result
            self.model_availability_cache[cache_key] = is_available
            
            return is_available
            
        except requests.exceptions.Timeout:
            self.logger.error(f"Model availability check for {model_name} timed out after {timeout}s")
            return False
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Model availability check for {model_name} failed: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Unexpected error validating model {model_name}: {e}")
            return False
            
    def get_available_fallback_model(self, model_spec: ModelSpecification) -> Optional[ModelSpecification]:
        """
        Get an available fallback model with similar characteristics
        
        Args:
            model_spec: Original model specification that may be unavailable
            
        Returns:
            ModelSpecification: Available fallback model or None
        """
        # Define fallback chains based on specialization
        fallback_chains = {
            "advanced_reasoning": ["claude-sonnet", "llama-research", "gpt-4o-mini"],
            "balanced_reasoning": ["deepseek-r1", "llama-research", "gpt-4o-mini"],
            "research_synthesis": ["claude-sonnet", "qwen-research", "gpt-4o-mini"],
            "code_generation": ["codestral", "claude-sonnet", "gpt-4o-mini"],
            "code_analysis": ["deepseek-coder", "claude-sonnet", "gpt-4o-mini"],
            "general_purpose": ["llama-fast", "claude-sonnet"],
            "quick_analysis": ["gpt-4o-mini", "llama-research"]
        }
        
        current_specialization = model_spec.specialization
        fallback_options = fallback_chains.get(current_specialization, ["gpt-4o-mini"])
        
        for fallback_key in fallback_options:
            if fallback_key in self.model_catalog:
                fallback_spec = self.model_catalog[fallback_key]
                if self.validate_model_availability(fallback_spec.model_name):
                    self.logger.info(f"Using fallback model {fallback_spec.model_name} for {model_spec.model_name}")
                    return fallback_spec
                    
        self.logger.error(f"No available fallback models found for {model_spec.model_name}")
        return None
        
    def validate_model_selection(self, model_spec: ModelSpecification, task_requirements: Dict[str, Any]) -> bool:
        """
        Validate that selected model meets task requirements
        
        Args:
            model_spec: Selected model specification
            task_requirements: Requirements for the task
            
        Returns:
            bool: True if model meets requirements
        """
        
        # Check context window requirements
        required_context = task_requirements.get("context_window", 4000)
        if model_spec.context_window < required_context:
            self.logger.warning(f"Model {model_spec.model_name} context window "
                              f"({model_spec.context_window}) < required ({required_context})")
            return False
            
        # Check confidence threshold
        required_confidence = task_requirements.get("min_confidence", 0.70)
        if model_spec.confidence_threshold < required_confidence:
            self.logger.warning(f"Model {model_spec.model_name} confidence threshold "
                              f"({model_spec.confidence_threshold}) < required ({required_confidence})")
            return False
            
        # Check cost constraints
        max_cost = task_requirements.get("max_cost_per_token", 0.0001)
        if model_spec.cost_per_token > max_cost:
            self.logger.warning(f"Model {model_spec.model_name} cost "
                              f"({model_spec.cost_per_token}) > maximum ({max_cost})")
            return False
            
        return True
        
    def get_model_recommendations(self, command_name: str) -> List[Dict[str, Any]]:
        """Get model recommendations for a command"""
        
        recommendations = []
        
        if command_name in self.selection_rules:
            command_rules = self.selection_rules[command_name]
            
            for focus_area, model_key in command_rules.items():
                if model_key in self.model_catalog:
                    model_spec = self.model_catalog[model_key]
                    recommendations.append({
                        "focus_area": focus_area,
                        "model_name": model_spec.model_name,
                        "specialization": model_spec.specialization,
                        "reasoning_capability": model_spec.reasoning_capability,
                        "cost_per_token": model_spec.cost_per_token,
                        "confidence_threshold": model_spec.confidence_threshold
                    })
                    
        return recommendations


# Global selector instance
_global_model_selector: Optional[RomanModelSelector] = None

def get_model_selector() -> RomanModelSelector:
    """Get global model selector instance"""
    global _global_model_selector
    
    if _global_model_selector is None:
        _global_model_selector = RomanModelSelector()
        
    return _global_model_selector


def select_optimal_model(
    agent_name: str,
    command_name: str, 
    focus_tags: List[str] = None,
    quality_requirement: str = "standard"
) -> str:
    """
    Convenience function to get optimal model name for agent
    
    Usage in Roman system:
    model_name = select_optimal_model("foundational-rag-agent", "analyze", ["#architecture"])
    
    Args:
        agent_name: Name of the ottomator agent
        command_name: Command being executed
        focus_tags: Focus areas for the task
        quality_requirement: Quality level
        
    Returns:
        str: OpenRouter model name for the task
    """
    selector = get_model_selector()
    model_spec = selector.select_model_for_agent(agent_name, command_name, focus_tags, quality_requirement)
    return model_spec.model_name


# Testing function
def test_model_selector():
    """Test model selector functionality"""
    print("Testing Roman Model Selector...")
    print("=" * 50)
    
    selector = get_model_selector()
    
    # Test agent-specific selection
    print("1. Agent-specific model selection:")
    test_cases = [
        ("foundational-rag-agent", "analyze", ["#architecture"]),
        ("r1-distill-rag", "analyze", ["#security"]),
        ("deepseek-coder", "implement", ["#backend"]),
        ("pydantic-ai-advanced-researcher", "generate-prp", ["#research"])
    ]
    
    for agent_name, command, focus_tags in test_cases:
        model_spec = selector.select_model_for_agent(agent_name, command, focus_tags)
        print(f"   {agent_name} + {command} + {focus_tags}:")
        print(f"     → {model_spec.model_name}")
        print(f"     → Specialization: {model_spec.specialization}")
        print(f"     → Confidence: {model_spec.confidence_threshold}")
        print()
    
    # Test quality adjustments
    print("2. Quality requirement adjustments:")
    base_agent = "foundational-rag-agent"
    for quality in ["fast", "standard", "premium"]:
        model_spec = selector.select_model_for_agent(base_agent, "analyze", quality_requirement=quality)
        print(f"   {quality}: {model_spec.model_name}")
    
    # Test validation
    print("\n3. Model validation:")
    model_spec = selector.model_catalog["claude-sonnet"]
    requirements = {
        "context_window": 50000,
        "min_confidence": 0.90,
        "max_cost_per_token": 0.0001
    }
    
    is_valid = selector.validate_model_selection(model_spec, requirements)
    print(f"   Claude Sonnet validation: {is_valid}")
    
    # Test recommendations
    print("\n4. Command recommendations:")
    recommendations = selector.get_model_recommendations("analyze")
    for rec in recommendations[:3]:
        print(f"   {rec['focus_area']}: {rec['model_name']}")
    
    print("\nRoman Model Selector test completed!")
    return selector


if __name__ == "__main__":
    test_selector = test_model_selector()