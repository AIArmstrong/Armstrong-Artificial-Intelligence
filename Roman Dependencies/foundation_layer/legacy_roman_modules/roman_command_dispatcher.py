"""
AAI Roman Command Dispatcher - Integration layer for Claude to dispatch to Roman controller

This module provides the critical integration that allows existing .claude/commands/ files 
to seamlessly use the Roman Command System while maintaining backward compatibility.

Author: AAI Roman Command System Integration Fix
Version: 1.0
Created: 2025-01-23
"""

import os
import sys
import json
import logging
from typing import Dict, List, Optional, Any, Callable
from pathlib import Path
from dataclasses import dataclass
import importlib.util

# Import Roman system components
try:
    from .roman_execution_controller import (
        RomanExecutionController, 
        BlockingValidationError, 
        UserApprovalRequiredError,
        StepConfig,
        ValidationLevel
    )
    from .roman_tool_executor import RomanToolExecutor
except ImportError:
    # Fallback for direct execution
    sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
    from roman_execution_controller import (
        RomanExecutionController,
        BlockingValidationError,
        UserApprovalRequiredError, 
        StepConfig,
        ValidationLevel
    )
    from roman_tool_executor import RomanToolExecutor


@dataclass
class CommandDispatchResult:
    """Result of command dispatch to Roman system"""
    success: bool
    command_name: str
    execution_time: float
    error_message: str = ""
    user_approval_required: bool = False
    blocked_by_validation: bool = False
    recovery_actions: List[str] = None
    step_results: List[Dict[str, Any]] = None
    
    def __post_init__(self):
        if self.recovery_actions is None:
            self.recovery_actions = []
        if self.step_results is None:
            self.step_results = []


class RomanCommandDispatcher:
    """
    Dispatches Claude commands to Roman execution system
    
    This class serves as the integration bridge between existing .claude/commands/
    and the new Roman Command System, providing seamless transition while 
    maintaining all existing functionality.
    """
    
    def __init__(self, available_tools: Optional[Dict[str, Callable]] = None):
        """
        Initialize Roman command dispatcher
        
        Args:
            available_tools: Dictionary of available Claude tools
        """
        self.available_tools = available_tools or {}
        self.logger = self._setup_logging()
        self.command_mappings = self._load_command_mappings()
        self.active_controllers: Dict[str, RomanExecutionController] = {}
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for command dispatcher"""
        logger = logging.getLogger("roman_command_dispatcher")
        logger.setLevel(logging.INFO)
        
        # Create file handler for dispatcher logs
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/roman_dispatcher.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _parse_command_frontmatter(self, command_file: str) -> Dict[str, Any]:
        """Parse YAML frontmatter from command file to extract instruction reference"""
        try:
            with open(command_file, 'r') as f:
                content = f.read()
                
            # Extract YAML frontmatter
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 2:
                    try:
                        import yaml
                        frontmatter = yaml.safe_load(parts[1])
                        return frontmatter or {}
                    except (ImportError, yaml.YAMLError):
                        # Fallback: parse simple key: value pairs
                        frontmatter = {}
                        for line in parts[1].strip().split('\n'):
                            if ':' in line:
                                key, value = line.split(':', 1)
                                frontmatter[key.strip()] = value.strip().strip('"')
                        return frontmatter
                        
        except Exception as e:
            self.logger.warning(f"Could not parse frontmatter from {command_file}: {e}")
            
        return {}
        
    def _load_command_mappings(self) -> Dict[str, Dict[str, str]]:
        """Load command to instruction file mappings by scanning command files"""
        mappings = {}
        
        # Scan .claude/commands/ directory for command files
        commands_dir = Path("/mnt/c/Users/Brandon/AAI/.claude/commands")
        
        if commands_dir.exists():
            for command_file in commands_dir.glob("*.md"):
                command_name = command_file.stem
                
                # Parse frontmatter to check for instruction reference
                frontmatter = self._parse_command_frontmatter(str(command_file))
                instruction_ref = frontmatter.get("instruction", "")
                
                # Determine if Roman system is enabled
                roman_enabled = bool(instruction_ref)
                
                # Build full path to instruction file
                instruction_file = ""
                if instruction_ref:
                    if instruction_ref.startswith("/"):
                        instruction_file = instruction_ref
                    else:
                        instruction_file = f"/mnt/c/Users/Brandon/AAI/{instruction_ref}"
                
                mappings[command_name] = {
                    "instruction_file": instruction_file,
                    "command_file": str(command_file),
                    "roman_enabled": roman_enabled,
                    "frontmatter": frontmatter
                }
                
                self.logger.debug(f"Loaded command mapping: {command_name} -> {instruction_file}")
        
        # Add fallback mappings for known Roman commands if not found
        fallback_mappings = {
            "generate-prp": "/mnt/c/Users/Brandon/AAI/brain/instructions/generate-prp.md",
            "implement": "/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md",
            "analyze": "/mnt/c/Users/Brandon/AAI/brain/instructions/analyze.md",
            "test": "/mnt/c/Users/Brandon/AAI/brain/instructions/test.md"
        }
        
        for cmd_name, instruction_file in fallback_mappings.items():
            if cmd_name not in mappings and Path(instruction_file).exists():
                mappings[cmd_name] = {
                    "instruction_file": instruction_file,
                    "command_file": f"/mnt/c/Users/Brandon/AAI/.claude/commands/{cmd_name}.md",
                    "roman_enabled": True,
                    "frontmatter": {}
                }
                self.logger.debug(f"Added fallback mapping: {cmd_name}")
        
        self.logger.info(f"Loaded {len(mappings)} command mappings ({len([m for m in mappings.values() if m['roman_enabled']])} Roman-enabled)")
        return mappings
        
    def is_roman_enabled(self, command_name: str) -> bool:
        """Check if command has Roman system enabled"""
        mapping = self.command_mappings.get(command_name, {})
        return mapping.get("roman_enabled", False)
        
    def get_instruction_file(self, command_name: str) -> Optional[str]:
        """Get instruction file path for command"""
        mapping = self.command_mappings.get(command_name, {})
        instruction_file = mapping.get("instruction_file")
        
        if instruction_file and Path(instruction_file).exists():
            return instruction_file
        return None
        
    def dispatch_command(
        self, 
        command_name: str, 
        command_args: Dict[str, Any] = None,
        user_context: Dict[str, Any] = None
    ) -> CommandDispatchResult:
        """
        Dispatch command to Roman execution system
        
        Args:
            command_name: Name of command to execute
            command_args: Arguments passed to command
            user_context: User context and preferences
            
        Returns:
            CommandDispatchResult: Result of command execution
        """
        import time
        start_time = time.time()
        
        self.logger.info(f"Dispatching command: {command_name}")
        
        try:
            # Check if Roman system is enabled for this command
            if not self.is_roman_enabled(command_name):
                return CommandDispatchResult(
                    success=False,
                    command_name=command_name,
                    execution_time=time.time() - start_time,
                    error_message=f"Roman system not enabled for command: {command_name}"
                )
                
            # Get instruction file
            instruction_file = self.get_instruction_file(command_name)
            if not instruction_file:
                return CommandDispatchResult(
                    success=False,
                    command_name=command_name,
                    execution_time=time.time() - start_time,
                    error_message=f"Instruction file not found for command: {command_name}"
                )
                
            # Create Roman execution controller
            controller = RomanExecutionController(
                command_name=command_name,
                instruction_file=instruction_file,
                available_tools=self.available_tools
            )
            
            # Store active controller for potential user interaction
            self.active_controllers[command_name] = controller
            
            # Inject user context into controller
            if user_context:
                controller.execution_state['user_context'] = user_context
            if command_args:
                controller.execution_state['command_args'] = command_args
                
            # Execute command through Roman system
            success = controller.execute_command()
            
            # Get execution results
            status = controller.get_execution_status()
            
            return CommandDispatchResult(
                success=success,
                command_name=command_name,
                execution_time=time.time() - start_time,
                step_results=[{
                    "completed_steps": status["completed_steps"],
                    "total_steps": status["total_steps"],
                    "execution_time": status["execution_time"]
                }]
            )
            
        except BlockingValidationError as e:
            self.logger.error(f"Command blocked by validation: {e.validation_type}")
            return CommandDispatchResult(
                success=False,
                command_name=command_name,
                execution_time=time.time() - start_time,
                error_message=e.message,
                blocked_by_validation=True,
                recovery_actions=e.recovery_actions
            )
            
        except UserApprovalRequiredError as e:
            self.logger.info(f"User approval required for step: {e.step_id}")
            return CommandDispatchResult(
                success=False,
                command_name=command_name,
                execution_time=time.time() - start_time,
                error_message=e.message,
                user_approval_required=True,
                recovery_actions=[f"Approve step {e.step_id} to continue"]
            )
            
        except Exception as e:
            self.logger.error(f"Command dispatch failed: {e}")
            return CommandDispatchResult(
                success=False,
                command_name=command_name,
                execution_time=time.time() - start_time,
                error_message=str(e)
            )
            
    def handle_user_approval(self, command_name: str, step_id: str, response: str) -> bool:
        """
        Handle user approval for active command
        
        Args:
            command_name: Name of command requiring approval
            step_id: Step ID requiring approval
            response: User response (approve/deny/details)
            
        Returns:
            bool: True if approved, False if denied
        """
        controller = self.active_controllers.get(command_name)
        if not controller:
            self.logger.error(f"No active controller found for command: {command_name}")
            return False
            
        return controller.handle_approval_response(step_id, response)
        
    def get_command_status(self, command_name: str) -> Optional[Dict[str, Any]]:
        """Get status of active command"""
        controller = self.active_controllers.get(command_name)
        if not controller:
            return None
            
        return controller.get_execution_status()
        
    def list_pending_approvals(self, command_name: str = None) -> List[Dict[str, Any]]:
        """List pending approval requests"""
        pending = []
        
        controllers = (
            {command_name: self.active_controllers[command_name]} 
            if command_name and command_name in self.active_controllers
            else self.active_controllers
        )
        
        for cmd_name, controller in controllers.items():
            cmd_pending = controller.execution_state.get('pending_approvals', [])
            for approval in cmd_pending:
                pending.append({
                    'command_name': cmd_name,
                    'step_id': approval['step_id'],
                    'timestamp': approval['timestamp'],
                    'template': approval['template'],
                    'timeout_minutes': approval['timeout_minutes']
                })
                
        return pending
        
    def create_command_wrapper(self, command_name: str) -> Callable:
        """
        Create a wrapper function for existing command integration
        
        This allows existing command files to call Roman system with:
        roman_dispatch = dispatcher.create_command_wrapper("implement")
        result = roman_dispatch(args={"type": "feature", "scope": "user_auth"})
        
        Args:
            command_name: Name of command to wrap
            
        Returns:
            Callable: Wrapper function for command
        """
        def command_wrapper(
            args: Dict[str, Any] = None, 
            context: Dict[str, Any] = None
        ) -> CommandDispatchResult:
            """Generated wrapper for {command_name} command"""
            return self.dispatch_command(
                command_name=command_name,
                command_args=args or {},
                user_context=context or {}
            )
            
        command_wrapper.__name__ = f"{command_name}_roman_wrapper"
        command_wrapper.__doc__ = f"Roman system wrapper for {command_name} command"
        
        return command_wrapper
        
    def integrate_with_claude_tools(self, claude_tools: Dict[str, Callable]) -> None:
        """
        Integrate dispatcher with Claude's available tools
        
        Args:
            claude_tools: Dictionary of Claude's available tools
        """
        self.available_tools.update(claude_tools)
        self.logger.info(f"Integrated with {len(claude_tools)} Claude tools")
        
        # Update existing controllers with new tools
        for controller in self.active_controllers.values():
            if controller.tool_executor:
                controller.tool_executor.available_tools.update(claude_tools)
                
    def cleanup_completed_commands(self) -> None:
        """Clean up completed command controllers"""
        completed = []
        for cmd_name, controller in self.active_controllers.items():
            status = controller.get_execution_status()
            if status["status"] == "completed":
                completed.append(cmd_name)
                
        for cmd_name in completed:
            del self.active_controllers[cmd_name]
            self.logger.info(f"Cleaned up completed controller: {cmd_name}")
            
    def get_system_health(self) -> Dict[str, Any]:
        """Get overall system health status"""
        health = {
            "active_commands": len(self.active_controllers),
            "roman_enabled_commands": len([
                cmd for cmd, info in self.command_mappings.items() 
                if info.get("roman_enabled", False)
            ]),
            "total_commands": len(self.command_mappings),
            "pending_approvals": len(self.list_pending_approvals()),
            "available_tools": len(self.available_tools)
        }
        
        # Check instruction file availability
        missing_instructions = []
        for cmd_name, info in self.command_mappings.items():
            if info.get("roman_enabled", False):
                instruction_file = info.get("instruction_file")
                if not instruction_file or not Path(instruction_file).exists():
                    missing_instructions.append(cmd_name)
                    
        health["missing_instruction_files"] = missing_instructions
        health["system_ready"] = len(missing_instructions) == 0
        
        return health


# Global dispatcher instance for easy access
_global_dispatcher: Optional[RomanCommandDispatcher] = None

def get_dispatcher(tools: Dict[str, Callable] = None) -> RomanCommandDispatcher:
    """Get global Roman command dispatcher instance"""
    global _global_dispatcher
    
    if _global_dispatcher is None:
        _global_dispatcher = RomanCommandDispatcher(available_tools=tools)
    elif tools:
        _global_dispatcher.integrate_with_claude_tools(tools)
        
    return _global_dispatcher


def roman_dispatch(
    command_name: str,
    args: Dict[str, Any] = None,
    context: Dict[str, Any] = None,
    tools: Dict[str, Callable] = None
) -> CommandDispatchResult:
    """
    Convenience function for dispatching commands to Roman system
    
    Usage:
        result = roman_dispatch("implement", 
                               args={"type": "feature", "scope": "auth"},
                               tools=claude_tools)
    
    Args:
        command_name: Name of command to execute
        args: Command arguments
        context: User context
        tools: Available Claude tools
        
    Returns:
        CommandDispatchResult: Result of command execution
    """
    dispatcher = get_dispatcher(tools)
    return dispatcher.dispatch_command(command_name, args, context)


# Test and example usage
def test_roman_dispatcher():
    """Test the Roman command dispatcher"""
    print("Testing Roman Command Dispatcher...")
    print("=" * 50)
    
    # Create mock tools
    mock_tools = {
        'Read': lambda file_path: f"Mock content from {file_path}",
        'Write': lambda file_path, content: f"Mock write to {file_path}",
        'Edit': lambda file_path, old_string, new_string: f"Mock edit in {file_path}",
        'TodoWrite': lambda todos: f"Mock todo update: {len(todos)} items",
        'Bash': lambda command: f"Mock bash: {command}"
    }
    
    # Create dispatcher
    dispatcher = RomanCommandDispatcher(available_tools=mock_tools)
    
    print(f"1. Dispatcher created with {len(mock_tools)} tools")
    
    # Check system health
    health = dispatcher.get_system_health()
    print(f"2. System health:")
    for key, value in health.items():
        print(f"   {key}: {value}")
    
    # Test command dispatch
    print(f"\n3. Testing command dispatch...")
    
    # Test non-Roman command
    result = dispatcher.dispatch_command("non-existent-command")
    print(f"   Non-existent command: {'SUCCESS' if result.success else 'FAILED'}")
    print(f"   Error: {result.error_message}")
    
    # Test Roman-enabled command (if instruction file exists)
    if dispatcher.is_roman_enabled("implement"):
        try:
            result = dispatcher.dispatch_command(
                "implement",
                command_args={"type": "feature", "scope": "test"},
                user_context={"user_id": "test_user"}
            )
            print(f"   Implement command: {'SUCCESS' if result.success else 'FAILED'}")
            if not result.success:
                print(f"   Error: {result.error_message}")
                if result.blocked_by_validation:
                    print(f"   Blocked by validation: {result.recovery_actions}")
        except Exception as e:
            print(f"   Implement command: FAILED with exception: {e}")
    else:
        print(f"   Implement command: Not Roman-enabled or instruction file missing")
    
    print(f"\n4. Testing wrapper creation...")
    wrapper = dispatcher.create_command_wrapper("test")
    print(f"   Created wrapper: {wrapper.__name__}")
    
    print(f"\n5. Testing approval handling...")
    pending = dispatcher.list_pending_approvals()
    print(f"   Pending approvals: {len(pending)}")
    
    return dispatcher


if __name__ == "__main__":
    test_dispatcher = test_roman_dispatcher()
    print("\nRoman Command Dispatcher test completed!")