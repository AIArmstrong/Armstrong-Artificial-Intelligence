"""
Apollo's Workflow Parsing Engine
Divine transformation of chaotic user input into crystalline workflow structure

Aesthetic Philosophy: Transform complex orchestration commands into beautiful, 
intuitive parameter structures that enable rather than complicate.
"""

from typing import Dict, List, Optional, Union, Tuple
from dataclasses import dataclass
from enum import Enum
import re
from pydantic import BaseModel, Field


class WorkflowStage(Enum):
    """Crystalline workflow stages for innovation orchestration"""
    IDEA = "idea"
    RESEARCH = "research" 
    LEARN = "learn"
    PLAN = "plan"
    ANALYZE = "analyze"
    EXECUTE = "execute"
    INNOVATE = "innovate"


class CognitiveMode(Enum):
    """Cognitive enhancement modes for divine execution"""
    CREATIVE_DETERMINISM = "creative_determinism"
    REFLEX_PREPARATION = "reflex_preparation"
    GRADIENT_COORDINATION = "gradient_coordination"
    AESTHETIC_MODE = "aesthetic_mode"


@dataclass
class WorkflowParameters:
    """Elegant parameter structure for innovation orchestration"""
    
    # Core Innovation Elements
    idea: str
    stages: List[WorkflowStage] = None
    
    # Agent Coordination
    apollo_dionysus: bool = False
    synthesis_focus: bool = False
    parallel_mode: bool = False
    delegate: bool = False
    
    # Cognitive Enhancement
    cognitive_depth: str = "adaptive"
    reflex_preparation: bool = False
    ultrathink: bool = False
    aesthetic_mode: bool = False
    
    # Resource Optimization
    research_depth: str = "comprehensive"
    efficiency_mode: bool = False
    wave_mode: bool = False
    
    # Quality Standards
    confidence_threshold: float = 0.85
    aesthetic_coherence_target: float = 8.5


class WorkflowParsingEngine:
    """
    Apollo's divine parsing engine - transforms user intentions into structured beauty
    
    Philosophy: Every command should feel like invoking divine intelligence,
    not operating complex machinery.
    """
    
    def __init__(self):
        self.aesthetic_patterns = self._initialize_aesthetic_patterns()
        self.workflow_intentions = self._initialize_workflow_intentions()
    
    def parse_innovation_command(self, command_args: List[str]) -> WorkflowParameters:
        """
        Transform user command into elegant workflow parameters
        
        Args:
            command_args: Raw command arguments from user
            
        Returns:
            WorkflowParameters: Crystalline parameter structure
        """
        # Extract core idea with aesthetic intelligence
        idea = self._extract_idea(command_args)
        
        # Parse workflow stages with intuitive recognition
        stages = self._parse_stages(command_args)
        
        # Detect coordination preferences
        coordination = self._parse_coordination_preferences(command_args)
        
        # Identify cognitive enhancement requests
        cognitive = self._parse_cognitive_enhancements(command_args)
        
        # Optimize resource allocation patterns
        resources = self._parse_resource_optimization(command_args)
        
        return WorkflowParameters(
            idea=idea,
            stages=stages,
            **coordination,
            **cognitive,
            **resources
        )
    
    def _extract_idea(self, args: List[str]) -> str:
        """Extract the core innovation idea with aesthetic intelligence"""
        # Look for quoted strings first (highest priority)
        quoted_pattern = r'"([^"]*)"'
        quoted_matches = re.findall(quoted_pattern, ' '.join(args))
        if quoted_matches:
            return quoted_matches[0]
        
        # Extract non-flag arguments as idea components
        idea_components = []
        for arg in args:
            if not arg.startswith('--') and not arg.startswith('-'):
                idea_components.append(arg)
        
        return ' '.join(idea_components) if idea_components else "innovation opportunity"
    
    def _parse_stages(self, args: List[str]) -> List[WorkflowStage]:
        """Parse workflow stages with intuitive recognition"""
        stage_arg = self._get_flag_value(args, '--stage')
        if not stage_arg:
            return None  # Full workflow by default
        
        stage_names = [s.strip() for s in stage_arg.split(',')]
        stages = []
        
        for stage_name in stage_names:
            try:
                stages.append(WorkflowStage(stage_name.lower()))
            except ValueError:
                # Graceful handling of unrecognized stages
                continue
        
        return stages if stages else None
    
    def _parse_coordination_preferences(self, args: List[str]) -> Dict:
        """Parse agent coordination preferences with aesthetic intelligence"""
        return {
            'apollo_dionysus': '--apollo-dionysus' in args,
            'synthesis_focus': '--synthesis-focus' in args,
            'parallel_mode': '--parallel-mode' in args,
            'delegate': '--delegate' in args,
        }
    
    def _parse_cognitive_enhancements(self, args: List[str]) -> Dict:
        """Parse cognitive enhancement requests"""
        cognitive_depth = self._get_flag_value(args, '--cognitive-depth', 'adaptive')
        
        return {
            'cognitive_depth': cognitive_depth,
            'reflex_preparation': '--reflex-preparation' in args,
            'ultrathink': '--ultrathink' in args,
            'aesthetic_mode': '--aesthetic-mode' in args,
        }
    
    def _parse_resource_optimization(self, args: List[str]) -> Dict:
        """Parse resource optimization preferences"""
        research_depth = self._get_flag_value(args, '--research-depth', 'comprehensive')
        
        return {
            'research_depth': research_depth,
            'efficiency_mode': '--efficiency-mode' in args,
            'wave_mode': '--wave-mode' in args,
        }
    
    def _get_flag_value(self, args: List[str], flag: str, default: str = None) -> Optional[str]:
        """Extract value for a specific flag with elegant error handling"""
        try:
            flag_index = args.index(flag)
            if flag_index + 1 < len(args):
                next_arg = args[flag_index + 1]
                # Handle both --flag=value and --flag value formats
                if '=' in flag:
                    return flag.split('=', 1)[1]
                elif not next_arg.startswith('-'):
                    return next_arg
        except ValueError:
            pass
        
        # Check for --flag=value format
        for arg in args:
            if arg.startswith(f"{flag}="):
                return arg.split('=', 1)[1]
        
        return default
    
    def _initialize_aesthetic_patterns(self) -> Dict:
        """Initialize patterns for aesthetic command recognition"""
        return {
            'beauty_keywords': ['elegant', 'beautiful', 'aesthetic', 'divine', 'crystalline'],
            'efficiency_keywords': ['fast', 'efficient', 'optimized', 'lincoln', 'axe'],
            'creativity_keywords': ['creative', 'innovative', 'breakthrough', 'revolutionary'],
        }
    
    def _initialize_workflow_intentions(self) -> Dict:
        """Initialize workflow intention recognition patterns"""
        return {
            'full_workflow': ['complete', 'full', 'comprehensive', 'end-to-end'],
            'research_focus': ['research', 'investigate', 'study', 'analyze'],
            'planning_focus': ['plan', 'strategy', 'roadmap', 'architecture'],
            'implementation_focus': ['build', 'create', 'implement', 'execute'],
        }
    
    def generate_usage_examples(self) -> List[str]:
        """Generate beautiful usage examples for documentation"""
        return [
            '/innovate "build AI assistant" --research-depth=comprehensive --aesthetic-mode',
            '/innovate --stage=research,plan "enhance AAI capabilities" --parallel-mode',
            '/innovate "revolutionary idea" --apollo-dionysus --synthesis-focus',
            '/innovate "complex solution" --efficiency-mode --delegate --wave-mode',
            '/innovate [idea] --cognitive-depth=adaptive --reflex-preparation --ultrathink'
        ]


class WorkflowValidator:
    """
    Divine validation ensuring workflow parameters meet aesthetic and functional standards
    """
    
    @staticmethod
    def validate_parameters(params: WorkflowParameters) -> Tuple[bool, List[str]]:
        """
        Validate workflow parameters with aesthetic intelligence
        
        Returns:
            Tuple[bool, List[str]]: (is_valid, validation_messages)
        """
        messages = []
        
        # Validate core idea presence
        if not params.idea or params.idea.strip() == "":
            messages.append("Innovation requires a divine spark - please provide an idea")
        
        # Validate confidence thresholds
        if params.confidence_threshold < 0.7:
            messages.append("Confidence threshold too low for divine execution (minimum: 0.7)")
        
        # Validate aesthetic coherence target
        if params.aesthetic_coherence_target < 8.0:
            messages.append("Aesthetic coherence target below Apollo's standards (minimum: 8.0)")
        
        # Validate stage combinations
        if params.stages and WorkflowStage.INNOVATE in params.stages:
            if len(params.stages) == 1:
                messages.append("INNOVATE stage requires prior workflow stages for synthesis")
        
        return len(messages) == 0, messages
    
    @staticmethod
    def optimize_parameters(params: WorkflowParameters) -> WorkflowParameters:
        """
        Optimize parameters for maximum aesthetic and functional beauty
        """
        # Apply Lincoln's Axe principle for efficiency mode
        if params.efficiency_mode:
            params.confidence_threshold = max(params.confidence_threshold, 0.85)
            params.aesthetic_coherence_target = max(params.aesthetic_coherence_target, 8.5)
        
        # Enable aesthetic mode for high-visibility innovations
        if any(keyword in params.idea.lower() for keyword in ['ui', 'interface', 'design', 'user']):
            params.aesthetic_mode = True
        
        # Auto-enable parallel processing for complex workflows
        if params.stages and len(params.stages) > 3:
            params.parallel_mode = True
        
        return params


# Divine Export Interface
__all__ = [
    'WorkflowParsingEngine',
    'WorkflowParameters', 
    'WorkflowStage',
    'CognitiveMode',
    'WorkflowValidator'
]