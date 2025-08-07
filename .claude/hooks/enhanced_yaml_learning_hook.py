#!/usr/bin/env python3
"""
Enhanced YAML Learning Hook for Claude
Intelligently routes learning events to appropriate YAML files based on content analysis.
Integrates with AAI's structured YAML learning system for machine-parseable pattern recognition.
Provides pre-action pattern checking to reference learned lessons before operations.
"""

import sys
import json
import yaml
from pathlib import Path
from datetime import datetime
import re
import traceback
import uuid

# YAML Learning system paths
YAML_LEARNING_BASE = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning")
PROBLEM_ECHOES = YAML_LEARNING_BASE / "problem-echoes.yaml"
GLOBAL_INSIGHTS = YAML_LEARNING_BASE / "global-insights.yaml"
ROMAN_COMMANDS = YAML_LEARNING_BASE / "roman-commands.yaml"
LEARNING_LOG = YAML_LEARNING_BASE / "learning-log.yaml"
LOG_PATTERNS = YAML_LEARNING_BASE / "log.yaml"

class EnhancedYAMLLearningHook:
    """Enhanced hook to intelligently route learnings to appropriate YAML files."""
    
    def __init__(self):
        self.routing_rules = {
            "problem_echoes": {
                "patterns": [r"repeat", r"cycle", r"again", r"same.*error", r"pattern.*continues"],
                "file": PROBLEM_ECHOES,
                "structure": "echo_registry"
            },
            "global_insights": {
                "patterns": [r"breakthrough", r"insight", r"discovery", r"cross.*domain", r"foundational"],
                "file": GLOBAL_INSIGHTS,
                "structure": "domains"
            },
            "roman_commands": {
                "patterns": [r"command", r"roman", r"framework", r"execution", r"validation"],
                "file": ROMAN_COMMANDS,
                "structure": "domains"
            },
            "learning_log": {
                "patterns": [r"learning", r"lesson", r"experience", r"general"],
                "file": LEARNING_LOG,
                "structure": "learning_events"
            }
        }
        
        self.patterns_to_watch = {
            # Progress tracking issues - Route to problem-echoes
            r"(progress|completion).*(backwards|regress|lost|reset)": {
                "type": "progress-tracking-regression",
                "severity": "critical",
                "category": "progress_loss"
            },
            
            # State management issues - Route to problem-echoes
            r"(state|data|initialization).*(reset|lost|overwritten)": {
                "type": "state-reset-cycle", 
                "severity": "critical",
                "category": "state_management"
            },
            
            # Permission violations - Route to problem-echoes
            r"(protected|permission|unauthorized).*(edit|modify|access)": {
                "type": "protected-file-violation",
                "severity": "critical", 
                "category": "security_violation"
            },
            
            # Breakthrough insights - Route to global-insights
            r"(discovered|breakthrough|insight|foundational)": {
                "type": "breakthrough-insight",
                "severity": "breakthrough",
                "category": "knowledge_acquisition"
            },
            
            # Roman command patterns - Route to roman-commands
            r"(roman|command|framework|validation)": {
                "type": "framework-learning",
                "severity": "high",
                "category": "creative_determinism"
            },
            
            # General learning - Route to learning-log
            r"(learning|lesson|experience)": {
                "type": "general-learning",
                "severity": "medium",
                "category": "general"
            }
        }
        
    def check_for_learning_opportunities(self, operation: str, context: dict) -> bool:
        """Check if an operation contains patterns that should trigger learning capture."""
        operation_lower = operation.lower()
        
        for pattern, config in self.patterns_to_watch.items():
            if re.search(pattern, operation_lower):
                self.route_learning_to_yaml(
                    operation=operation,
                    pattern_config=config,
                    context=context
                )
                return True
                
        return False
    
    def route_learning_to_yaml(self, operation: str, pattern_config: dict, context: dict):
        """Intelligently route learning event to appropriate YAML file."""
        try:
            # Determine routing based on content analysis
            target_file = self._determine_routing(operation, pattern_config)
            
            # Create structured learning entry
            learning_entry = self._create_yaml_entry(operation, pattern_config, context)
            
            # Write to appropriate YAML file
            self._write_to_yaml_file(target_file, learning_entry, pattern_config)
            
            print(f"✅ Learning routed to {target_file.name}: {pattern_config['type']} ({pattern_config['severity']})")
                
        except Exception as e:
            print(f"Failed to capture learning to YAML system: {e}")
            traceback.print_exc()
    
    def _determine_routing(self, operation: str, pattern_config: dict) -> Path:
        """Determine which YAML file should receive this learning event."""
        operation_lower = operation.lower()
        category = pattern_config.get('category', '')
        
        # Smart routing based on content and category
        if any(word in operation_lower for word in ['repeat', 'cycle', 'again']) or 'violation' in category:
            return PROBLEM_ECHOES
        elif any(word in operation_lower for word in ['breakthrough', 'insight', 'discovery', 'foundational']):
            return GLOBAL_INSIGHTS
        elif any(word in operation_lower for word in ['roman', 'command', 'framework']):
            return ROMAN_COMMANDS
        else:
            return LEARNING_LOG
    
    def _create_yaml_entry(self, operation: str, pattern_config: dict, context: dict) -> dict:
        """Create structured YAML learning entry."""
        return {
            "event_id": f"learn_{uuid.uuid4().hex[:12]}",
            "timestamp": datetime.now().isoformat(),
            "event_type": pattern_config.get('type', 'unknown'),
            "severity": pattern_config.get('severity', 'info'),
            "domain": pattern_config.get('category', 'general'),
            "description": operation[:500],
            "context": context,
            "pattern": pattern_config.get('type', '').replace('-', '_'),
            "auto_captured": True,
            "tags": [
                pattern_config.get('type', '').replace('-', '_'),
                'auto_captured',
                pattern_config.get('category', 'general').replace('-', '_')
            ],
            "evidence": context.get('evidence', []),
            "prevention_protocol": context.get('prevention', 'Pattern monitoring active'),
            "resolution": context.get('resolution', 'Automatic learning capture')
        }
    
    def _write_to_yaml_file(self, target_file: Path, entry: dict, pattern_config: dict):
        """Write learning entry to specific YAML file with proper structure."""
        target_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Load existing YAML or create new structure
        if target_file.exists():
            with open(target_file, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f) or {}
        else:
            data = self._create_yaml_file_structure(target_file)
        
        # Update timestamp
        data['last_updated'] = datetime.now().strftime("%Y-%m-%dT[CURRENT-TIME]")
        
        # Add entry to appropriate section
        if target_file == PROBLEM_ECHOES:
            self._add_to_problem_echoes(data, entry)
        elif target_file == GLOBAL_INSIGHTS:
            self._add_to_global_insights(data, entry)
        elif target_file == ROMAN_COMMANDS:
            self._add_to_roman_commands(data, entry)
        else:  # Default to learning_log structure
            self._add_to_learning_log(data, entry)
        
        # Write back to file
        with open(target_file, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
    
    def _create_yaml_file_structure(self, target_file: Path) -> dict:
        """Create appropriate YAML structure for new files."""
        base_structure = {
            "version": "1.0",
            "last_updated": datetime.now().strftime("%Y-%m-%dT[CURRENT-TIME]"),
            "context_signature": f"{target_file.stem}_learning_v1",
            "relevance_threshold": 0.80
        }
        
        if target_file == PROBLEM_ECHOES:
            base_structure["echo_registry"] = {}
        elif target_file == GLOBAL_INSIGHTS:
            base_structure["domains"] = {}
        elif target_file == ROMAN_COMMANDS:
            base_structure["domains"] = {}
        else:
            base_structure["learning_events"] = []
            
        return base_structure
    
    def _add_to_problem_echoes(self, data: dict, entry: dict):
        """Add entry to problem-echoes.yaml structure."""
        echo_id = f"{entry['pattern']}_echo_{entry['event_id'][-6:]}"
        
        if "echo_registry" not in data:
            data["echo_registry"] = {}
            
        data["echo_registry"][echo_id] = {
            "echo_id": echo_id,
            "severity": entry['severity'],
            "occurrences": 1,
            "first_detected": entry['timestamp'],
            "last_occurrence": entry['timestamp'],
            "echo_pattern": entry['description'],
            "context_signatures": [entry['pattern']],
            "resolution_effectiveness": 0.0,
            "echo_status": "new_detection",
            "prevention_protocol": entry['prevention_protocol']
        }
    
    def _add_to_global_insights(self, data: dict, entry: dict):
        """Add entry to global-insights.yaml structure."""
        domain = entry['domain']
        
        if "domains" not in data:
            data["domains"] = {}
        if domain not in data["domains"]:
            data["domains"][domain] = {"patterns": []}
            
        pattern_entry = {
            "pattern_id": entry['event_id'],
            "severity": entry['severity'],
            "frequency": 1,
            "last_occurrence": entry['timestamp'],
            "context_tags": entry['tags'],
            "description": entry['description'],
            "effectiveness_score": 0.85,
            "evidence": entry['evidence']
        }
        
        data["domains"][domain]["patterns"].append(pattern_entry)
    
    def _add_to_roman_commands(self, data: dict, entry: dict):
        """Add entry to roman-commands.yaml structure."""
        domain = entry['domain']
        
        if "domains" not in data:
            data["domains"] = {}
        if domain not in data["domains"]:
            data["domains"][domain] = {"patterns": []}
            
        pattern_entry = {
            "pattern_id": entry['event_id'],
            "severity": entry['severity'],
            "frequency": 1,
            "last_occurrence": entry['timestamp'],
            "context_tags": entry['tags'],
            "description": entry['description'],
            "effectiveness_score": 0.80,
            "evidence": entry['evidence']
        }
        
        data["domains"][domain]["patterns"].append(pattern_entry)
    
    def _add_to_learning_log(self, data: dict, entry: dict):
        """Add entry to learning-log.yaml structure."""
        if "learning_events" not in data:
            data["learning_events"] = []
            
        data["learning_events"].append(entry)
    
    def get_pattern_references(self, operation_type: str, context: dict) -> list:
        """Reference existing YAML patterns before operations."""
        references = []
        
        for yaml_file in [PROBLEM_ECHOES, GLOBAL_INSIGHTS, ROMAN_COMMANDS, LEARNING_LOG]:
            if yaml_file.exists():
                try:
                    with open(yaml_file, 'r', encoding='utf-8') as f:
                        data = yaml.safe_load(f) or {}
                    
                    # Extract relevant patterns
                    patterns = self._extract_patterns(data, operation_type, context)
                    if patterns:
                        references.extend(patterns)
                        
                except Exception as e:
                    print(f"Warning: Could not read {yaml_file.name}: {e}")
        
        return references
    
    def _extract_patterns(self, data: dict, operation_type: str, context: dict) -> list:
        """Extract relevant patterns from YAML data."""
        patterns = []
        operation_lower = operation_type.lower()
        
        # Search through different YAML structures
        if "echo_registry" in data:
            for echo_id, echo_data in data["echo_registry"].items():
                if any(keyword in echo_data.get("echo_pattern", "").lower() for keyword in [operation_lower]):
                    patterns.append({
                        "source": "problem-echoes",
                        "pattern": echo_data.get("echo_pattern", ""),
                        "prevention": echo_data.get("prevention_protocol", "")
                    })
        
        if "domains" in data:
            for domain, domain_data in data["domains"].items():
                if "patterns" in domain_data:
                    for pattern in domain_data["patterns"]:
                        if operation_lower in pattern.get("description", "").lower():
                            patterns.append({
                                "source": "insights/commands",
                                "pattern": pattern.get("description", ""),
                                "effectiveness": pattern.get("effectiveness_score", 0.0)
                            })
        
        return patterns
    
    def on_error(self, error_info: dict):
        """Capture learnings from errors to YAML system."""
        try:
            error_type = error_info.get("type", "unknown_error")
            error_msg = error_info.get("message", "No error message")
            
            # Check if this is a critical error pattern
            for pattern, config in self.patterns_to_watch.items():
                if re.search(pattern, error_msg.lower()):
                    self.route_learning_to_yaml(
                        operation=f"Error occurred: {error_msg}",
                        pattern_config=config,
                        context={
                            **error_info,
                            "auto_detected": True,
                            "error_context": "System error triggered automatic learning capture"
                        }
                    )
                    return
                    
            # Generic error capture for unmatched patterns
            self.route_learning_to_yaml(
                operation=f"System error: {error_msg}",
                pattern_config={
                    "type": "system-error",
                    "severity": "error",
                    "category": "system_reliability"
                },
                context=error_info
            )
            
        except Exception as e:
            print(f"Failed to capture error learning: {e}")
    
    def on_completion(self, result_info: dict):
        """Check for learning opportunities in completed operations."""
        operation = result_info.get("operation", "")
        
        # Check for specific completion patterns that indicate learning
        completion_patterns = [
            (r"went backwards|regressed", {"type": "progress-regression", "severity": "critical", "category": "progress_tracking"}),
            (r"lost|missing|not reflected", {"type": "data-loss", "severity": "critical", "category": "data_preservation"}),
            (r"should have been|was supposed to", {"type": "expectation-mismatch", "severity": "medium", "category": "requirement_analysis"}),
            (r"discovered|found out|realized", {"type": "insight-discovery", "severity": "breakthrough", "category": "knowledge_acquisition"})
        ]
        
        result_text = str(result_info).lower()
        
        for pattern, config in completion_patterns:
            if re.search(pattern, result_text):
                self.route_learning_to_yaml(
                    operation=f"Completion pattern detected: {operation}",
                    pattern_config=config,
                    context={**result_info, "completion_analysis": True}
                )

# Initialize global enhanced hook
learning_hook = EnhancedYAMLLearningHook()

# Pre-action pattern reference function
def check_learned_patterns(operation_type: str, context: dict = None) -> dict:
    """Check existing YAML patterns before executing operations."""
    context = context or {}
    references = learning_hook.get_pattern_references(operation_type, context)
    
    if references:
        print(f"📚 Found {len(references)} relevant learned patterns for '{operation_type}':")
        for ref in references:
            print(f"  - {ref['source']}: {ref['pattern'][:100]}...")
    
    return {"references": references, "count": len(references)}

# Export hook functions for integration
def on_operation(operation: str, context: dict = None):
    """Hook called during operations to check for learning opportunities."""
    context = context or {}
    learning_hook.check_for_learning_opportunities(operation, context)

def on_error(error_info: dict):
    """Hook called when errors occur."""
    learning_hook.on_error(error_info)

def on_completion(result_info: dict):
    """Hook called when operations complete."""
    learning_hook.on_completion(result_info)

def pre_operation_check(operation_type: str, params: dict):
    """Pre-operation check for potential issues and pattern references."""
    # Check learned patterns first
    pattern_check = check_learned_patterns(operation_type, params)
    
    # Additional checks for potential issues
    warnings = []
    
    # Check for state preservation needs
    if operation_type in ["enhance", "modify", "update"]:
        if "state_preservation" not in params:
            warnings.append({
                "type": "state_preservation_missing",
                "message": "Enhancement operation without explicit state preservation",
                "recommendation": "Load existing state before modifications"
            })
    
    # Check for progress tracking
    if operation_type in ["initialize", "reset", "create"]:
        if "preserve_progress" not in params:
            warnings.append({
                "type": "progress_tracking_risk",
                "message": "Initialization without progress preservation check",
                "recommendation": "Verify if existing progress should be preserved"
            })
    
    # Log warnings as learning opportunities to YAML system
    for warning in warnings:
        learning_hook.route_learning_to_yaml(
            operation=f"Pre-operation warning: {warning['message']}",
            pattern_config={
                "type": "prevention-opportunity",
                "severity": "warning",
                "category": "prevention_protocol"
            },
            context={
                "operation_type": operation_type,
                "params": params,
                "recommendation": warning["recommendation"],
                "prevention_check": True
            }
        )
    
    return {
        "warnings": warnings, 
        "proceed": True,
        "learned_patterns": pattern_check
    }

if __name__ == "__main__":
    # Test the enhanced YAML routing system
    test_context = {
        "module": "problem_resolution_tracker",
        "action": "enhancement", 
        "result": "progress went backwards from 47% to 39.2%",
        "evidence": ["Integration tests show 100% pass rate", "Mathematical reconstruction proves higher progress"],
        "prevention": "Implement state preservation layer, use versioned state management"
    }
    
    print("Testing enhanced YAML learning system...")
    
    # Test pre-action pattern checking
    print("\n1. Checking learned patterns before operation:")
    check_learned_patterns("enhancement", {"module": "tracker"})
    
    # Test YAML routing for different pattern types
    print("\n2. Testing YAML routing:")
    
    # This should route to problem-echoes.yaml (repeat pattern)
    on_operation(
        "Enhanced module but progress regressed again from 47% to 39.2%",
        test_context
    )
    
    # This should route to global-insights.yaml (breakthrough pattern)
    on_operation(
        "Discovered breakthrough insight about state preservation in AAI",
        {**test_context, "type": "insight_discovery"}
    )
    
    # This should route to roman-commands.yaml (command pattern)
    on_operation(
        "Roman command framework validation prevented critical error",
        {**test_context, "type": "command_success"}
    )
    
    # Test error capture routing
    on_error({
        "type": "state_reset_error",
        "message": "State was reset during enhancement operation - this is a repeating cycle",
        "module": "test_module"
    })
    
    print("\n✅ Enhanced YAML learning system test complete")
    print("✅ Check YAML files in AI-Intelligence/brain/workflows/feedback-learning/ for structured entries")