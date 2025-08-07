#!/usr/bin/env python3
"""
Automatic Learning Hook for Claude
Ensures all critical errors and insights are automatically captured to the existing feedback-learning.md system.
Integrates with AAI's existing learning infrastructure to prevent pattern repetition.
"""

import sys
import json
import yaml
from pathlib import Path
from datetime import datetime
import re
import traceback

# Feedback learning system path
FEEDBACK_LEARNING_PATH = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning.md")

class LearningHook:
    """Hook to automatically capture learnings to existing feedback-learning.md system."""
    
    def __init__(self):
        self.patterns_to_watch = {
            # Progress tracking issues
            r"(progress|completion).*(backwards|regress|lost|reset)": {
                "type": "progress-tracking-regression",
                "severity": "Critical Error",
                "category": "progress-loss"
            },
            
            # State management issues  
            r"(state|data|initialization).*(reset|lost|overwritten)": {
                "type": "state-reset-cycle", 
                "severity": "Critical Error",
                "category": "state-management"
            },
            
            # Permission violations
            r"(protected|permission|unauthorized).*(edit|modify|access)": {
                "type": "protected-file-violation",
                "severity": "Critical Learning", 
                "category": "security-violation"
            },
            
            # Integration failures
            r"(integration|compatibility).*(fail|error|break)": {
                "type": "integration-failure",
                "severity": "Critical Error",
                "category": "system-integration"
            },
            
            # Achievement invisibility
            r"(work|achievement|progress).*(invisible|hidden|not reflected)": {
                "type": "achievement-invisibility",
                "severity": "Critical Pattern",
                "category": "visibility-tracking"
            },
            
            # Task completion issues
            r"(task|todo).*(not completed|false positive|verification fail)": {
                "type": "task-completion-verification",
                "severity": "Critical Error", 
                "category": "task-management"
            },
            
            # Learning opportunities
            r"(should have|need to|must).*(log|capture|remember)": {
                "type": "learning-opportunity",
                "severity": "Enhancement",
                "category": "process-improvement"
            }
        }
        
    def check_for_learning_opportunities(self, operation: str, context: dict) -> bool:
        """Check if an operation contains patterns that should trigger learning capture."""
        operation_lower = operation.lower()
        
        for pattern, config in self.patterns_to_watch.items():
            if re.search(pattern, operation_lower):
                self.capture_to_feedback_learning(
                    operation=operation,
                    pattern_config=config,
                    context=context
                )
                return True
                
        return False
    
    def capture_to_feedback_learning(self, operation: str, pattern_config: dict, context: dict):
        """Capture learning event to existing feedback-learning.md system."""
        try:
            timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")
            
            # Create learning entry following existing format
            learning_entry = f"""
### {timestamp} | {pattern_config['category']} | {pattern_config['severity']} | Auto-captured: {pattern_config['type']}
**Critical Pattern**: {operation[:200]}{"..." if len(operation) > 200 else ""}

**Context**: {context}

**Evidence**: Auto-detected by learning hook system during operation execution.

**Prevention**: Pattern monitoring active - will detect similar issues automatically in future operations.

**Pattern**: #{pattern_config['type']} #auto-captured #critical-learning

"""
            
            # Append to feedback-learning.md
            if FEEDBACK_LEARNING_PATH.exists():
                with open(FEEDBACK_LEARNING_PATH, 'a', encoding='utf-8') as f:
                    f.write(learning_entry)
                    
                print(f"✓ Learning automatically captured to feedback-learning.md: {pattern_config['type']} ({pattern_config['severity']})")
            else:
                print(f"Warning: feedback-learning.md not found at {FEEDBACK_LEARNING_PATH}")
                # Create file if it doesn't exist
                FEEDBACK_LEARNING_PATH.parent.mkdir(parents=True, exist_ok=True)
                with open(FEEDBACK_LEARNING_PATH, 'w', encoding='utf-8') as f:
                    f.write("# Feedback Learning System\n\n## Automatic Learning Capture Active\n\n")
                    f.write(learning_entry)
                print(f"✓ Created feedback-learning.md and captured: {pattern_config['type']}")
                
        except Exception as e:
            print(f"Failed to capture learning to feedback-learning.md: {e}")
            traceback.print_exc()
    
    def on_error(self, error_info: dict):
        """Capture learnings from errors to feedback-learning.md."""
        try:
            error_type = error_info.get("type", "unknown_error")
            error_msg = error_info.get("message", "No error message")
            
            # Check if this is a critical error pattern
            for pattern, config in self.patterns_to_watch.items():
                if re.search(pattern, error_msg.lower()):
                    self.capture_to_feedback_learning(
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
            self.capture_to_feedback_learning(
                operation=f"System error: {error_msg}",
                pattern_config={
                    "type": "system-error",
                    "severity": "Error",
                    "category": "system-reliability"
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
            (r"went backwards|regressed", {"type": "progress-regression", "severity": "Critical Error", "category": "progress-tracking"}),
            (r"lost|missing|not reflected", {"type": "data-loss", "severity": "Critical Error", "category": "data-preservation"}),
            (r"should have been|was supposed to", {"type": "expectation-mismatch", "severity": "Learning", "category": "requirement-analysis"}),
            (r"discovered|found out|realized", {"type": "insight-discovery", "severity": "Breakthrough", "category": "knowledge-acquisition"})
        ]
        
        result_text = str(result_info).lower()
        
        for pattern, config in completion_patterns:
            if re.search(pattern, result_text):
                self.capture_to_feedback_learning(
                    operation=f"Completion pattern detected: {operation}",
                    pattern_config=config,
                    context={**result_info, "completion_analysis": True}
                )
                
    def create_pre_operation_check(self):
        """Create a function that checks for potential issues before operations."""
        def pre_operation_check(operation_type: str, params: dict) -> dict:
            """Check for potential issues before executing operation."""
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
            
            # Log warnings as learning opportunities to feedback-learning.md
            for warning in warnings:
                self.capture_to_feedback_learning(
                    operation=f"Pre-operation warning: {warning['message']}",
                    pattern_config={
                        "type": "prevention-opportunity",
                        "severity": "Warning",
                        "category": "prevention-protocol"
                    },
                    context={
                        "operation_type": operation_type,
                        "params": params,
                        "recommendation": warning["recommendation"],
                        "prevention_check": True
                    }
                )
            
            return {"warnings": warnings, "proceed": True}
            
        return pre_operation_check


# Initialize global hook
learning_hook = LearningHook()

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
    """Pre-operation check for potential issues."""
    checker = learning_hook.create_pre_operation_check()
    return checker(operation_type, params)


if __name__ == "__main__":
    # Test the hook with the progress regression example
    test_context = {
        "module": "problem_resolution_tracker",
        "action": "enhancement", 
        "result": "progress went backwards from 47% to 39.2%",
        "test_mode": True
    }
    
    print("Testing automatic learning hook integration with feedback-learning.md...")
    
    # This should trigger automatic capture to feedback-learning.md
    on_operation(
        "Enhanced module but progress regressed from 47% to 39.2%",
        test_context
    )
    
    # Test error capture
    on_error({
        "type": "state_reset_error",
        "message": "State was reset during enhancement operation",
        "module": "test_module"
    })
    
    # Test completion analysis
    on_completion({
        "operation": "test_enhancement",
        "result": "discovered that state preservation is critical"
    })
    
    print("✓ Automatic learning hook test complete - check feedback-learning.md for captured entries")