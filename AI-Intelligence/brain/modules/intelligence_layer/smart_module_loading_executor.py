"""
Smart Module Loading Executor - Makes brain/CLAUDE.md triggers actually execute

This module implements the execution layer for Smart Module Loading, converting
the trigger descriptions in CLAUDE.md into actual module loading and execution.

Author: AAI Smart Module Loading Implementation
Version: 1.0
Created: 2025-01-23
"""

import sys
import os
import re
import json
import importlib
import logging
from typing import Dict, List, Any, Optional, Callable, Set
from pathlib import Path
from dataclasses import dataclass, field
from datetime import datetime

# Add brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

@dataclass
class ModuleLoadResult:
    """Result of loading a module"""
    success: bool
    module_name: str
    functions_available: List[str] = field(default_factory=list)
    error: str = ""
    load_time: float = 0.0

@dataclass
class IntelligenceLayer:
    """Intelligence layer configuration"""
    name: str
    module_path: str
    activation_function: str
    confidence_threshold: float = 0.85
    auto_triggers: List[str] = field(default_factory=list)

class SmartModuleLoadingExecutor:
    """
    Executes Smart Module Loading based on triggers from CLAUDE.md
    
    This system analyzes command context and automatically loads/activates
    the appropriate intelligence modules based on defined trigger patterns.
    """
    
    def __init__(self):
        """Initialize smart module loading executor"""
        self.logger = self._setup_logging()
        self.loaded_modules = {}
        self.active_layers = set()
        
        # Define intelligence layers based on CLAUDE.md
        self.intelligence_layers = {
            'MEMORY': IntelligenceLayer(
                name='MEMORY',
                module_path='mem0-memory-enhancement',
                activation_function='activate_memory_intelligence',
                auto_triggers=['ALWAYS']
            ),
            'FOUNDATION': IntelligenceLayer(
                name='FOUNDATION',
                module_path='brain.core.foundation',
                activation_function='activate_foundation_intelligence',
                auto_triggers=['ALWAYS']
            ),
            'HYBRID_RAG': IntelligenceLayer(
                name='HYBRID_RAG',
                module_path='foundational-rag-agent',
                activation_function='activate_hybrid_rag',
                auto_triggers=['semantic_analysis_needed', 'research_needed']
            ),
            'RESEARCH': IntelligenceLayer(
                name='RESEARCH',
                module_path='research-prp-integration',
                activation_function='activate_research_intelligence',
                auto_triggers=['research_needed', 'generate-prp']
            ),
            'REASONING': IntelligenceLayer(
                name='REASONING',
                module_path='r1-reasoning-integration',
                activation_function='activate_reasoning_intelligence',
                auto_triggers=['decision_required', 'confidence < 0.85']
            ),
            'TOOL_SELECTION': IntelligenceLayer(
                name='TOOL_SELECTION',
                module_path='smart-tool-selector',
                activation_function='activate_tool_intelligence',
                auto_triggers=['ALWAYS']
            ),
            'ORCHESTRATION': IntelligenceLayer(
                name='ORCHESTRATION',
                module_path='mcp-orchestrator',
                activation_function='activate_orchestration_intelligence',
                auto_triggers=['external_services', 'complex_tasks']
            ),
            'ARCHITECTURE': IntelligenceLayer(
                name='ARCHITECTURE',
                module_path='tech-stack-expert',
                activation_function='activate_architecture_intelligence',
                auto_triggers=['implementation_commands', 'architectural_decisions']
            )
        }
        
        # Define trigger patterns from CLAUDE.md
        self.trigger_patterns = {
            'confidence < 0.85': r'confidence.*?([0-7]\d|\d)%',
            '>3 tags detected': self._count_hashtags,
            '>3 decisions in session': self._count_decisions,
            'semantic analysis needed': lambda text: any(word in text.lower() for word in ['semantic', 'meaning', 'similarity', 'embedding']),
            'performance review mode': lambda text: 'performance' in text.lower() and 'review' in text.lower(),
            'task completion + score ≥4.0': self._check_completion_score,
            'decision required': lambda text: any(word in text.lower() for word in ['decision', 'choose', 'decide', 'option']),
            'ideation needed': lambda text: any(word in text.lower() for word in ['idea', 'brainstorm', 'creative', 'innovate']),
            'architectural decisions': lambda text: any(word in text.lower() for word in ['architecture', 'design', 'structure', 'pattern']),
            'user_provides_idea': lambda text: any(word in text.lower() for word in ['implement', 'create', 'build', 'make']),
            'generate-prp': lambda text: 'generate-prp' in text.lower() or '/generate-prp' in text,
            'prp_approved': lambda text: 'approved' in text.lower() and 'prp' in text.lower(),
            'success_tracking': lambda text: any(word in text.lower() for word in ['success', 'completion', 'finished']),
            'research_needed': lambda text: any(word in text.lower() for word in ['research', 'documentation', 'learn', 'study']),
            'implementation_commands': lambda text: any(cmd in text.lower() for cmd in ['/implement', 'implement', 'code', 'develop']),
            'analysis_commands': lambda text: any(cmd in text.lower() for cmd in ['/analyze', 'analyze', 'review', 'audit']),
            'external_services': lambda text: any(word in text.lower() for word in ['api', 'service', 'external', 'integration']),
            'complex_tasks': lambda text: len(text.split()) > 50  # Long, complex requests
        }
        
        self.logger.info("Smart Module Loading Executor initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for smart module loading"""
        logger = logging.getLogger("smart_module_loading")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/smart_module_loading.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger

    def analyze_and_load_modules(self, command_text: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Analyze command context and automatically load appropriate modules
        
        Args:
            command_text: The command or input text to analyze
            context: Additional context information
            
        Returns:
            Dict containing loaded modules and activation results
        """
        context = context or {}
        
        self.logger.info(f"Analyzing command for module loading: {command_text[:100]}...")
        
        # Detect triggered patterns
        triggered_patterns = self._detect_triggers(command_text, context)
        
        # Determine required intelligence layers
        required_layers = self._determine_required_layers(triggered_patterns, command_text)
        
        # Load and activate modules
        loading_results = {}
        for layer_name in required_layers:
            if layer_name in self.intelligence_layers:
                result = self._load_intelligence_layer(layer_name, command_text, context)
                loading_results[layer_name] = result
                
        # Load specific modules based on triggers
        specific_modules = self._get_specific_modules_for_triggers(triggered_patterns)
        for module_name in specific_modules:
            result = self._load_specific_module(module_name, command_text, context)
            loading_results[f"module_{module_name}"] = result
            
        return {
            'triggered_patterns': triggered_patterns,
            'required_layers': list(required_layers),
            'loading_results': loading_results,
            'active_layers': list(self.active_layers),
            'loaded_modules': list(self.loaded_modules.keys())
        }

    def _detect_triggers(self, text: str, context: Dict[str, Any]) -> List[str]:
        """Detect which trigger patterns are present in the text"""
        triggered = []
        
        for trigger_name, trigger_func in self.trigger_patterns.items():
            try:
                if callable(trigger_func):
                    if trigger_func(text):
                        triggered.append(trigger_name)
                elif isinstance(trigger_func, str):
                    if re.search(trigger_func, text, re.IGNORECASE):
                        triggered.append(trigger_name)
            except Exception as e:
                self.logger.warning(f"Trigger detection failed for {trigger_name}: {e}")
                
        self.logger.info(f"Detected triggers: {triggered}")
        return triggered

    def _count_hashtags(self, text: str) -> bool:
        """Count hashtags in text"""
        hashtags = re.findall(r'#\w+', text)
        return len(hashtags) > 3

    def _count_decisions(self, text: str) -> bool:
        """Count decision points in text"""
        decision_words = ['decision', 'choose', 'decide', 'option', 'alternative', 'either', 'or']
        count = sum(text.lower().count(word) for word in decision_words)
        return count > 3

    def _check_completion_score(self, text: str) -> bool:
        """Check for task completion with high score"""
        has_completion = any(word in text.lower() for word in ['completed', 'finished', 'done', 'success'])
        score_match = re.search(r'score[:\s]*([0-9\.]+)', text.lower())
        if has_completion and score_match:
            try:
                score = float(score_match.group(1))
                return score >= 4.0
            except ValueError:
                pass
        return False

    def _determine_required_layers(self, triggered_patterns: List[str], command_text: str) -> Set[str]:
        """Determine which intelligence layers should be activated"""
        required = set()
        
        # Always active layers
        required.add('MEMORY')
        required.add('FOUNDATION')
        required.add('TOOL_SELECTION')
        
        # Pattern-based activation
        for pattern in triggered_patterns:
            for layer_name, layer_config in self.intelligence_layers.items():
                if pattern in layer_config.auto_triggers or 'ALWAYS' in layer_config.auto_triggers:
                    required.add(layer_name)
                    
        # Command-specific activation
        if any(cmd in command_text.lower() for cmd in ['/analyze', 'analyze']):
            required.update(['HYBRID_RAG', 'REASONING', 'RESEARCH', 'FOUNDATION'])
            
        if any(cmd in command_text.lower() for cmd in ['/implement', 'implement']):
            required.update(['TOOL_SELECTION', 'ORCHESTRATION', 'ARCHITECTURE', 'REASONING'])
            
        if any(cmd in command_text.lower() for cmd in ['/generate-prp', 'generate-prp']):
            required.update(['MEMORY', 'RESEARCH', 'HYBRID_RAG', 'REASONING', 'TOOL_SELECTION'])
            
        return required

    def _get_specific_modules_for_triggers(self, triggered_patterns: List[str]) -> List[str]:
        """Get specific modules to load based on triggered patterns"""
        modules = []
        
        trigger_module_map = {
            'confidence < 0.85': ['intent-engine'],
            '>3 tags detected': ['tag-taxonomy'],
            '>3 decisions in session': ['trace-mapping'],
            'semantic analysis needed': ['openrouter-integration'],
            'performance review mode': ['score-tracker'],
            'task completion + score ≥4.0': ['sop-generator'],
            'decision required': ['decision-neural'],
            'ideation needed': ['idea-evaluator'],
            'architectural decisions': ['decision-neural'],
            'user_provides_idea': ['seamless-orchestrator', 'idea-evaluator'],
            'generate-prp': ['integration-aware-prp-enhancer', 'research-prp-integration'],
            'prp_approved': ['prp-scaffold'],
            'success_tracking': ['unified-analytics']
        }
        
        for pattern in triggered_patterns:
            if pattern in trigger_module_map:
                modules.extend(trigger_module_map[pattern])
                
        return list(set(modules))  # Remove duplicates

    def _load_intelligence_layer(self, layer_name: str, command_text: str, context: Dict[str, Any]) -> ModuleLoadResult:
        """Load and activate an intelligence layer"""
        if layer_name in self.active_layers:
            return ModuleLoadResult(
                success=True,
                module_name=layer_name,
                functions_available=[],
                error="Already active"
            )
            
        layer_config = self.intelligence_layers[layer_name]
        
        try:
            start_time = datetime.now()
            
            # Try to load the module
            module = self._import_module_safely(layer_config.module_path)
            
            if module:
                # Store the loaded module
                self.loaded_modules[layer_name] = module
                self.active_layers.add(layer_name)
                
                # Get available functions
                functions = [attr for attr in dir(module) if callable(getattr(module, attr)) and not attr.startswith('_')]
                
                load_time = (datetime.now() - start_time).total_seconds()
                
                self.logger.info(f"Successfully loaded intelligence layer: {layer_name}")
                
                return ModuleLoadResult(
                    success=True,
                    module_name=layer_name,
                    functions_available=functions,
                    load_time=load_time
                )
            else:
                return ModuleLoadResult(
                    success=False,
                    module_name=layer_name,
                    error="Module not found or failed to import"
                )
                
        except Exception as e:
            self.logger.error(f"Failed to load intelligence layer {layer_name}: {e}")
            return ModuleLoadResult(
                success=False,
                module_name=layer_name,
                error=str(e)
            )

    def _load_specific_module(self, module_name: str, command_text: str, context: Dict[str, Any]) -> ModuleLoadResult:
        """Load a specific module"""
        if module_name in self.loaded_modules:
            return ModuleLoadResult(
                success=True,
                module_name=module_name,
                functions_available=[],
                error="Already loaded"
            )
            
        try:
            start_time = datetime.now()
            
            # Try different import paths
            module_paths = [
                f'brain.modules.{module_name}',
                f'{module_name}',
                f'brain.modules.{module_name.replace("-", "_")}'
            ]
            
            module = None
            for path in module_paths:
                module = self._import_module_safely(path)
                if module:
                    break
                    
            if module:
                self.loaded_modules[module_name] = module
                functions = [attr for attr in dir(module) if callable(getattr(module, attr)) and not attr.startswith('_')]
                
                load_time = (datetime.now() - start_time).total_seconds()
                
                self.logger.info(f"Successfully loaded specific module: {module_name}")
                
                return ModuleLoadResult(
                    success=True,
                    module_name=module_name,
                    functions_available=functions,
                    load_time=load_time
                )
            else:
                return ModuleLoadResult(
                    success=False,
                    module_name=module_name,
                    error="Module not found in any import path"
                )
                
        except Exception as e:
            self.logger.error(f"Failed to load specific module {module_name}: {e}")
            return ModuleLoadResult(
                success=False,
                module_name=module_name,
                error=str(e)
            )

    def _import_module_safely(self, module_path: str) -> Optional[Any]:
        """Safely import a module without crashing"""
        try:
            return importlib.import_module(module_path)
        except ImportError:
            return None
        except Exception as e:
            self.logger.warning(f"Error importing {module_path}: {e}")
            return None

    def get_active_intelligence_summary(self) -> Dict[str, Any]:
        """Get summary of currently active intelligence"""
        return {
            'active_layers': list(self.active_layers),
            'loaded_modules': list(self.loaded_modules.keys()),
            'layer_count': len(self.active_layers),
            'module_count': len(self.loaded_modules),
            'intelligence_level': self._calculate_intelligence_level()
        }

    def _calculate_intelligence_level(self) -> str:
        """Calculate current intelligence level based on active layers"""
        layer_count = len(self.active_layers)
        
        if layer_count >= 7:
            return "Supreme Intelligence (Stage 3)"
        elif layer_count >= 5:
            return "Enhanced Intelligence (Stage 2)"  
        elif layer_count >= 3:
            return "Foundation Intelligence (Stage 1)"
        else:
            return "Basic Processing"

    def reset_intelligence_state(self):
        """Reset all loaded modules and active layers"""
        self.loaded_modules.clear()
        self.active_layers.clear()
        self.logger.info("Intelligence state reset")


# Global executor instance
_global_smart_loading_executor: Optional[SmartModuleLoadingExecutor] = None

def get_smart_loading_executor() -> SmartModuleLoadingExecutor:
    """Get global smart module loading executor instance"""
    global _global_smart_loading_executor
    
    if _global_smart_loading_executor is None:
        _global_smart_loading_executor = SmartModuleLoadingExecutor()
        
    return _global_smart_loading_executor


def auto_load_intelligence_for_command(command_text: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Convenience function to automatically load intelligence for a command
    
    Usage:
    result = auto_load_intelligence_for_command("/analyze security issues --focus performance")
    """
    executor = get_smart_loading_executor()
    return executor.analyze_and_load_modules(command_text, context)


def get_current_intelligence_level() -> Dict[str, Any]:
    """Get current intelligence level and active modules"""
    executor = get_smart_loading_executor()
    return executor.get_active_intelligence_summary()


# Testing function
def test_smart_module_loading():
    """Test smart module loading functionality"""
    print("Testing Smart Module Loading Executor...")
    print("=" * 50)
    
    executor = get_smart_loading_executor()
    
    # Test trigger detection
    print("1. Testing trigger detection:")
    test_commands = [
        "/analyze security issues with confidence 75%",
        "implement user authentication with #security #auth #encryption #api tags",
        "generate-prp for advanced search functionality",
        "I need help deciding between React and Vue for frontend"
    ]
    
    for cmd in test_commands:
        result = executor.analyze_and_load_modules(cmd)
        print(f"   Command: {cmd[:50]}...")
        print(f"   Triggers: {result['triggered_patterns']}")
        print(f"   Layers: {result['required_layers']}")
        print(f"   Success: {len([r for r in result['loading_results'].values() if r.success])}/{len(result['loading_results'])}")
        print()
    
    # Test intelligence level
    print("2. Current intelligence state:")
    summary = executor.get_active_intelligence_summary()
    for key, value in summary.items():
        print(f"   {key}: {value}")
    
    print("\nSmart Module Loading Executor test completed!")
    return executor


if __name__ == "__main__":
    test_executor = test_smart_module_loading()