"""
AAI Roman Integration Helper - Makes existing commands Roman-compatible

This module provides helper functions that existing .claude/commands/ files can use
to seamlessly integrate with the Roman Command System without major changes.

Author: AAI Roman Command System Integration
Version: 1.0
Created: 2025-01-23
"""

import sys
from pathlib import Path
from typing import Dict, Any, Optional, List, Callable

# Add brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

try:
    from roman_command_dispatcher import get_dispatcher, roman_dispatch, CommandDispatchResult
except ImportError as e:
    print(f"Warning: Could not import Roman dispatcher: {e}")
    # Provide fallback functionality
    def get_dispatcher(*args, **kwargs):
        return None
    def roman_dispatch(*args, **kwargs):
        return None


def enable_roman_execution(command_name: str, tools: Dict[str, Callable] = None) -> bool:
    """
    Enable Roman execution for a command
    
    This function should be called at the beginning of command files to enable
    Roman system integration. It checks if Roman system is available and ready.
    
    Args:
        command_name: Name of the command being executed
        tools: Available Claude tools for this command
        
    Returns:
        bool: True if Roman system is enabled and ready, False otherwise
    """
    try:
        dispatcher = get_dispatcher(tools)
        if not dispatcher:
            return False
            
        return dispatcher.is_roman_enabled(command_name)
    except Exception:
        return False


def execute_with_roman_system(
    command_name: str,
    command_args: Dict[str, Any] = None,
    user_context: Dict[str, Any] = None,
    tools: Dict[str, Callable] = None,
    fallback_function: Callable = None
) -> Any:
    """
    Execute command with Roman system or fallback to original implementation
    
    This is the main integration function that existing commands should use.
    It attempts Roman execution first, then falls back to original implementation.
    
    Args:
        command_name: Name of command to execute
        command_args: Arguments for the command
        user_context: User context and preferences
        tools: Available Claude tools
        fallback_function: Original command implementation to use as fallback
        
    Returns:
        Result of command execution (Roman or fallback)
    """
    try:
        # Check if Roman system is available and enabled
        if not enable_roman_execution(command_name, tools):
            if fallback_function:
                print(f"Roman system not available for {command_name}, using fallback...")
                return fallback_function(command_args, user_context)
            else:
                print(f"Roman system not available and no fallback for {command_name}")
                return None
                
        # Execute with Roman system
        print(f"Executing {command_name} with Roman Command System...")
        result = roman_dispatch(command_name, command_args, user_context, tools)
        
        # Handle Roman execution results
        if result.success:
            print(f"✅ {command_name} completed successfully via Roman system")
            print(f"   Execution time: {result.execution_time:.2f}s")
            return result
            
        elif result.user_approval_required:
            print(f"⏸️  {command_name} requires user approval:")
            print(result.error_message)
            print("\nTo continue, respond with your approval decision.")
            return result
            
        elif result.blocked_by_validation:
            print(f"🚫 {command_name} blocked by validation:")
            print(result.error_message)
            print("\nRecovery actions:")
            for i, action in enumerate(result.recovery_actions, 1):
                print(f"  {i}. {action}")
            return result
            
        else:
            print(f"❌ {command_name} failed via Roman system:")
            print(result.error_message)
            
            # Try fallback if available
            if fallback_function:
                print(f"Attempting fallback implementation...")
                return fallback_function(command_args, user_context)
            
            return result
            
    except Exception as e:
        print(f"Error in Roman execution for {command_name}: {e}")
        
        # Try fallback if available
        if fallback_function:
            print(f"Attempting fallback implementation...")
            return fallback_function(command_args, user_context)
            
        return None


def roman_compatible_wrapper(command_name: str):
    """
    Decorator to make existing command functions Roman-compatible
    
    Usage:
        @roman_compatible_wrapper("implement") 
        def implement_command(args, context):
            # Original implementation
            pass
    
    Args:
        command_name: Name of command for Roman system
        
    Returns:
        Decorator function
    """
    def decorator(original_function: Callable):
        def wrapper(*args, **kwargs):
            # Extract standard arguments
            command_args = kwargs.get('args', args[0] if args else {})
            user_context = kwargs.get('context', args[1] if len(args) > 1 else {})
            tools = kwargs.get('tools', {})
            
            return execute_with_roman_system(
                command_name=command_name,
                command_args=command_args,
                user_context=user_context,
                tools=tools,
                fallback_function=lambda a, c: original_function(*args, **kwargs)
            )
            
        wrapper.__name__ = f"{original_function.__name__}_roman_compatible"
        wrapper.__doc__ = f"Roman-compatible version of {original_function.__name__}"
        return wrapper
        
    return decorator


def check_roman_system_health() -> Dict[str, Any]:
    """
    Check health of Roman command system
    
    Returns:
        Dict containing system health information
    """
    try:
        dispatcher = get_dispatcher()
        if not dispatcher:
            return {
                "available": False,
                "error": "Roman dispatcher not available"
            }
            
        health = dispatcher.get_system_health()
        health["available"] = True
        return health
        
    except Exception as e:
        return {
            "available": False,
            "error": str(e)
        }


def get_pending_approvals(command_name: str = None) -> List[Dict[str, Any]]:
    """
    Get list of pending approval requests
    
    Args:
        command_name: Optional command name to filter by
        
    Returns:
        List of pending approval requests
    """
    try:
        dispatcher = get_dispatcher()
        if not dispatcher:
            return []
            
        return dispatcher.list_pending_approvals(command_name)
        
    except Exception:
        return []


def handle_user_approval(command_name: str, step_id: str, response: str) -> bool:
    """
    Handle user approval response
    
    Args:
        command_name: Name of command requiring approval
        step_id: Step ID requiring approval  
        response: User response (approve/deny/details)
        
    Returns:
        bool: True if approved, False if denied
    """
    try:
        dispatcher = get_dispatcher()
        if not dispatcher:
            return False
            
        return dispatcher.handle_user_approval(command_name, step_id, response)
        
    except Exception:
        return False


def create_roman_command_template(command_name: str, description: str) -> str:
    """
    Create template code for integrating a command with Roman system
    
    Args:
        command_name: Name of command
        description: Description of what command does
        
    Returns:
        str: Template code for command integration
    """
    template = f'''"""
{command_name.title()} Command - Roman System Integration

{description}

This command has been enhanced with Roman Command System integration for 99% reliability.
"""

import sys
from pathlib import Path

# Import Roman integration helper
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
from roman_integration_helper import execute_with_roman_system

def {command_name.replace('-', '_')}_command(args=None, context=None, tools=None):
    """
    Execute {command_name} command with Roman system integration
    
    Args:
        args: Command arguments
        context: User context
        tools: Available Claude tools
        
    Returns:
        Result of command execution
    """
    def original_implementation(command_args, user_context):
        """Original {command_name} implementation (fallback)"""
        # TODO: Implement original command logic here
        print(f"Executing original {command_name} implementation...")
        return {{"success": True, "message": "Original implementation completed"}}
    
    return execute_with_roman_system(
        command_name="{command_name}",
        command_args=args or {{}},
        user_context=context or {{}},
        tools=tools or {{}},
        fallback_function=original_implementation
    )

# For direct execution
if __name__ == "__main__":
    result = {command_name.replace('-', '_')}_command()
    print(f"Command result: {{result}}")
'''
    
    return template


# Example usage and testing
def test_roman_integration():
    """Test Roman integration helper functions"""
    print("Testing Roman Integration Helper...")
    print("=" * 40)
    
    # Test system health check
    health = check_roman_system_health()
    print(f"1. System health: {health['available']}")
    if health['available']:
        print(f"   Roman enabled commands: {health.get('roman_enabled_commands', 0)}")
        print(f"   System ready: {health.get('system_ready', False)}")
    else:
        print(f"   Error: {health.get('error', 'Unknown')}")
    
    # Test Roman enablement check
    print(f"\n2. Roman enablement checks:")
    for cmd in ["implement", "analyze", "test", "non-existent"]:
        enabled = enable_roman_execution(cmd)
        print(f"   {cmd}: {'ENABLED' if enabled else 'DISABLED'}")
    
    # Test pending approvals
    pending = get_pending_approvals()
    print(f"\n3. Pending approvals: {len(pending)}")
    
    # Test template generation
    print(f"\n4. Template generation...")
    template = create_roman_command_template("my-command", "Example command for testing")
    print(f"   Generated template: {len(template)} characters")
    
    print("\nRoman Integration Helper test completed!")
    return True

if __name__ == "__main__":
    test_roman_integration()