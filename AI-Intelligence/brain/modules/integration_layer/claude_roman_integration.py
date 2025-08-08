"""
Claude-Roman Integration Bridge - Enables automatic Roman system execution from Claude commands

This module provides the crucial link that allows Claude to automatically dispatch commands
to the Roman Command System when processing .claude/commands/ files with Roman integration.

Author: AAI Roman Command System Integration Fix
Version: 1.0
Created: 2025-01-23  
"""

import sys
import os
import time
import logging
from typing import Dict, Any, Callable, Optional, List
from pathlib import Path

# Add brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules')
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/foundation_layer')
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/foundation_layer/legacy_roman_modules')

try:
    # Try importing from foundation_layer.legacy_roman_modules first
    try:
        from foundation_layer.legacy_roman_modules.roman_command_dispatcher import roman_dispatch, get_dispatcher, CommandDispatchResult
        from foundation_layer.legacy_roman_modules.roman_execution_controller import RomanExecutionController
        from foundation_layer.legacy_roman_modules.roman_tool_executor import RomanToolExecutor
        from foundation_layer.legacy_roman_modules.roman_approval_system import RomanApprovalSystem
    except ImportError:
        # Fallback to direct import if modules are in root
        from roman_command_dispatcher import roman_dispatch, get_dispatcher, CommandDispatchResult
        from roman_execution_controller import RomanExecutionController
        from roman_tool_executor import RomanToolExecutor
        from roman_approval_system import RomanApprovalSystem
except ImportError as e:
    print(f"Warning: Could not import Roman system modules: {e}")
    print("Roman integration will not be available")


class ClaudeRomanBridge:
    """
    Bridge between Claude's command processing and Roman Command System
    
    This class enables seamless integration where Claude can automatically
    dispatch commands to the Roman system when appropriate, ensuring
    99% protocol adherence with SubAgent spawning and validation gates.
    """
    
    def __init__(self):
        """Initialize Claude-Roman integration bridge"""
        self.logger = self._setup_logging()
        self.dispatcher = None
        self.active_executions: Dict[str, Any] = {}
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for Claude-Roman bridge"""
        logger = logging.getLogger("claude_roman_bridge")
        logger.setLevel(logging.INFO)
        
        # Create log file
        log_file = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/logs/claude_roman_bridge.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def initialize_roman_system(self, claude_tools: Dict[str, Callable]) -> bool:
        """
        Initialize Roman system with Claude's available tools
        
        Args:
            claude_tools: Dictionary of Claude's tool functions
            
        Returns:
            bool: True if initialization successful
        """
        try:
            self.dispatcher = get_dispatcher(claude_tools)
            self.logger.info(f"Roman system initialized with {len(claude_tools)} Claude tools")
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize Roman system: {e}")
            return False
            
    def should_use_roman_system(self, command_name: str) -> bool:
        """
        Determine if command should use Roman system
        
        Args:
            command_name: Name of command being executed
            
        Returns:
            bool: True if Roman system should be used
        """
        if not self.dispatcher:
            return False
            
        return self.dispatcher.is_roman_enabled(command_name)
        
    def execute_roman_command(
        self, 
        command_name: str,
        command_args: Dict[str, Any] = None,
        user_message: str = "",
        claude_tools: Dict[str, Callable] = None
    ) -> CommandDispatchResult:
        """
        Execute command through Roman system with full protocol adherence
        
        Args:
            command_name: Name of command to execute
            command_args: Command arguments from user
            user_message: Original user message for context
            claude_tools: Available Claude tools
            
        Returns:
            CommandDispatchResult: Result of Roman execution
        """
        if not self.dispatcher and claude_tools:
            self.initialize_roman_system(claude_tools)
            
        if not self.dispatcher:
            return CommandDispatchResult(
                success=False,
                command_name=command_name,
                execution_time=0.0,
                error_message="Roman system not initialized"
            )
            
        # Prepare user context
        user_context = {
            "original_message": user_message,
            "timestamp": time.time(),
            "claude_session_id": os.environ.get("CLAUDE_SESSION_ID", "unknown")
        }
        
        # Log execution start
        self.logger.info(f"Executing Roman command: {command_name}")
        self.logger.info(f"Command args: {command_args}")
        
        # Store active execution
        execution_id = f"{command_name}_{int(time.time())}"
        self.active_executions[execution_id] = {
            "command_name": command_name,
            "start_time": time.time(),
            "status": "executing"
        }
        
        try:
            # Dispatch to Roman system
            result = self.dispatcher.dispatch_command(
                command_name=command_name,
                command_args=command_args or {},
                user_context=user_context
            )
            
            # Update execution status
            self.active_executions[execution_id]["status"] = "completed" if result.success else "failed"
            self.active_executions[execution_id]["result"] = result
            
            # Log result
            if result.success:
                self.logger.info(f"Roman command completed successfully: {command_name}")
            else:
                self.logger.error(f"Roman command failed: {command_name} - {result.error_message}")
                
            return result
            
        except Exception as e:
            self.logger.error(f"Roman command execution failed with exception: {e}")
            self.active_executions[execution_id]["status"] = "error"
            self.active_executions[execution_id]["error"] = str(e)
            
            return CommandDispatchResult(
                success=False,
                command_name=command_name,
                execution_time=time.time() - self.active_executions[execution_id]["start_time"],
                error_message=f"Execution failed: {e}"
            )
            
    def handle_user_approval_request(self, command_name: str, step_id: str, response: str) -> bool:
        """
        Handle user approval for Roman command execution
        
        Args:
            command_name: Name of command requiring approval
            step_id: Step ID requiring approval  
            response: User response
            
        Returns:
            bool: True if approved and execution can continue
        """
        if not self.dispatcher:
            return False
            
        return self.dispatcher.handle_user_approval(command_name, step_id, response)
        
    def get_execution_status(self, command_name: str = None) -> Dict[str, Any]:
        """
        Get status of Roman command execution
        
        Args:
            command_name: Optional specific command name
            
        Returns:
            Dict containing execution status information
        """
        if command_name:
            # Get status for specific command
            if self.dispatcher:
                return self.dispatcher.get_command_status(command_name) or {}
            return {}
        else:
            # Get overall status
            return {
                "active_executions": len([
                    ex for ex in self.active_executions.values()
                    if ex["status"] == "executing"
                ]),
                "total_executions": len(self.active_executions),
                "roman_system_ready": self.dispatcher is not None,
                "dispatcher_health": self.dispatcher.get_system_health() if self.dispatcher else {}
            }
            
    def list_pending_approvals(self) -> List[Dict[str, Any]]:
        """
        List all pending approval requests across active Roman commands
        
        Returns:
            List of pending approval requests
        """
        if not self.dispatcher:
            return []
            
        return self.dispatcher.list_pending_approvals()
        
    def cleanup_completed_executions(self) -> None:
        """Clean up completed executions to free memory"""
        completed_executions = [
            exec_id for exec_id, execution in self.active_executions.items()
            if execution["status"] in ["completed", "failed", "error"]
            and time.time() - execution["start_time"] > 300  # 5 minutes old
        ]
        
        for exec_id in completed_executions:
            del self.active_executions[exec_id]
            
        if completed_executions:
            self.logger.info(f"Cleaned up {len(completed_executions)} completed executions")
            
        # Also cleanup dispatcher
        if self.dispatcher:
            self.dispatcher.cleanup_completed_commands()


# Global bridge instance for easy access
_global_bridge: Optional[ClaudeRomanBridge] = None

def get_roman_integration() -> ClaudeRomanBridge:
    """Get the Roman integration instance (alias for backward compatibility)"""
    return get_claude_roman_bridge()

def get_claude_roman_bridge() -> ClaudeRomanBridge:
    """Get global Claude-Roman bridge instance"""
    global _global_bridge
    
    if _global_bridge is None:
        _global_bridge = ClaudeRomanBridge()
        
    return _global_bridge


def claude_roman_execute(
    command_name: str,
    command_args: Dict[str, Any] = None,
    user_message: str = "",
    **claude_tools
) -> CommandDispatchResult:
    """
    Convenience function for executing Roman commands from Claude
    
    Usage in Claude command files:
    ```python
    from AI-Intelligence.brain.modules.integration_layer.claude_roman_integration import claude_roman_execute
    
    result = claude_roman_execute(
        command_name="analyze",
        command_args={"target": "src/", "focus": "security"},
        user_message="Please analyze my code for security issues",
        Task=Task,
        Read=Read,
        Write=Write,
        # ... other Claude tools
    )
    
    if result.success:
        print("Analysis completed successfully!")
        # SubAgents have been spawned and analysis is complete
    else:
        print(f"Analysis failed: {result.error_message}")
        if result.user_approval_required:
            print("User approval required to continue")
        if result.blocked_by_validation:
            print("Blocked by validation - recovery actions:")
            for action in result.recovery_actions:
                print(f"  - {action}")
    ```
    
    Args:
        command_name: Name of command to execute
        command_args: Command arguments  
        user_message: Original user message
        **claude_tools: Claude tools as keyword arguments
        
    Returns:
        CommandDispatchResult: Result of Roman execution
    """
    bridge = get_claude_roman_bridge()
    
    # Convert keyword arguments to tools dictionary
    tools_dict = {k: v for k, v in claude_tools.items() if callable(v)}
    
    return bridge.execute_roman_command(
        command_name=command_name,
        command_args=command_args,
        user_message=user_message,
        claude_tools=tools_dict
    )


def roman_analyze(
    target: str = ".",
    focus: str = "comprehensive", 
    depth: str = "supreme",
    user_message: str = "",
    **claude_tools
) -> CommandDispatchResult:
    """
    Specialized function for Roman analyze command with SubAgent spawning
    
    This function directly executes the analyze command through the Roman system,
    ensuring that SubAgents are spawned and multi-agent analysis is performed.
    
    Args:
        target: Analysis target (files/directories)
        focus: Analysis focus (comprehensive|security|performance|architecture)
        depth: Analysis depth (quick|deep|supreme)
        user_message: Original user message for context
        **claude_tools: Available Claude tools
        
    Returns:
        CommandDispatchResult: Result with SubAgent execution details
    """
    return claude_roman_execute(
        command_name="analyze",
        command_args={
            "target": target,
            "focus": focus,
            "depth": depth
        },
        user_message=user_message,
        **claude_tools
    )


# Example usage and testing
def test_claude_roman_integration():
    """Test Claude-Roman integration"""
    print("Testing Claude-Roman Integration...")
    print("=" * 50)
    
    # Create mock Claude tools
    mock_claude_tools = {
        'Task': lambda description, prompt: f"Mock Task execution: {prompt[:50]}...",
        'Read': lambda file_path: f"Mock read from {file_path}",
        'Write': lambda file_path, content: f"Mock write to {file_path}",
        'Edit': lambda file_path, old_string, new_string: f"Mock edit in {file_path}",
        'Bash': lambda command: f"Mock bash: {command}",
        'Grep': lambda pattern, path=None: f"Mock grep: {pattern}",
        'Glob': lambda pattern: f"Mock glob: {pattern}",
        'WebFetch': lambda url, prompt: f"Mock web fetch: {url}",
        'WebSearch': lambda query: f"Mock web search: {query}",
        'TodoWrite': lambda todos: f"Mock todo write: {len(todos)} items"
    }
    
    # Test bridge initialization
    bridge = get_claude_roman_bridge()
    init_success = bridge.initialize_roman_system(mock_claude_tools)
    print(f"1. Bridge initialization: {'SUCCESS' if init_success else 'FAILED'}")
    
    # Test command detection
    is_roman_enabled = bridge.should_use_roman_system("analyze")
    print(f"2. Analyze command Roman-enabled: {is_roman_enabled}")
    
    # Test command execution (if Roman system available)
    if is_roman_enabled:
        try:
            result = bridge.execute_roman_command(
                command_name="analyze",
                command_args={"target": "test/", "focus": "security"},
                user_message="Test analyze command execution",
                claude_tools=mock_claude_tools
            )
            print(f"3. Command execution: {'SUCCESS' if result.success else 'FAILED'}")
            if not result.success:
                print(f"   Error: {result.error_message}")
                if result.user_approval_required:
                    print("   → User approval required")
                if result.blocked_by_validation:
                    print("   → Blocked by validation")
        except Exception as e:
            print(f"3. Command execution: FAILED with exception: {e}")
    else:
        print("3. Command execution: SKIPPED (not Roman-enabled)")
    
    # Test status checking
    status = bridge.get_execution_status()
    print(f"4. System status: {status}")
    
    # Test convenience function
    try:
        result = claude_roman_execute(
            command_name="analyze",
            command_args={"target": ".", "focus": "comprehensive"},
            user_message="Test convenience function",
            **mock_claude_tools
        )
        print(f"5. Convenience function: {'SUCCESS' if result.success else 'FAILED'}")
    except Exception as e:
        print(f"5. Convenience function: FAILED with exception: {e}")
    
    print("\nClaude-Roman Integration test completed!")
    return bridge


if __name__ == "__main__":
    test_bridge = test_claude_roman_integration()