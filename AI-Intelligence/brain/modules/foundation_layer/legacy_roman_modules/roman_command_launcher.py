#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Roman Command Launcher - The execution entry point for Claude commands

This module provides the actual execution mechanism that Claude can use to
run Roman-enhanced commands. It replaces the Python code blocks in markdown
files with proper executable code.

Author: AAI Roman Integration
Version: 1.0
Created: 2025-01-23
"""

import sys
import os
# Force UTF-8 encoding for Windows compatibility
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
import re
import argparse
import logging
from typing import Dict, Any, Optional, List
from pathlib import Path

# Add brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import Roman system components
from roman_command_integrator import execute_roman_command_full, get_roman_integrator
from roman_command_dispatcher import get_dispatcher, roman_dispatch
from smart_module_loading_executor import get_smart_loading_executor

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("roman_command_launcher")


class RomanCommandLauncher:
    """Launches Roman commands with full integration"""
    
    def __init__(self):
        """Initialize the command launcher"""
        self.integrator = get_roman_integrator()
        self.dispatcher = get_dispatcher()
        self.smart_loader = get_smart_loading_executor()
        
    def parse_command_args(self, command_string: str) -> tuple[str, str, List[str]]:
        """
        Parse command string into command name, arguments, and focus tags
        
        Args:
            command_string: Full command string like "/analyze src/ --focus security"
            
        Returns:
            Tuple of (command_name, target, focus_tags)
        """
        # Extract command name
        command_match = re.match(r'/(\w+[-\w]*)', command_string)
        if not command_match:
            raise ValueError(f"Invalid command format: {command_string}")
            
        command_name = command_match.group(1)
        
        # Extract target (everything after command until -- flags)
        remaining = command_string[len(f"/{command_name}"):].strip()
        
        # Split by -- flags
        parts = re.split(r'\s+--', remaining)
        target = parts[0].strip() if parts[0] else ""
        
        # Extract focus tags
        focus_tags = []
        for part in parts[1:]:
            if part.startswith('focus '):
                focus_value = part[6:].strip()
                focus_tags.append(f"#{focus_value}")
            elif part.startswith('type '):
                type_value = part[5:].strip()
                focus_tags.append(f"#{type_value}")
                
        return command_name, target, focus_tags
        
    def execute_command(self, command_string: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Execute a Roman command
        
        Args:
            command_string: Full command string
            context: Additional context for execution
            
        Returns:
            Execution result dictionary
        """
        try:
            # Parse command
            command_name, target, focus_tags = self.parse_command_args(command_string)
            
            logger.info(f"Executing Roman command: {command_name}")
            logger.info(f"Target: {target}")
            logger.info(f"Focus tags: {focus_tags}")
            
            # Check if command has Roman integration
            if not self.dispatcher.is_roman_enabled(command_name):
                # Try direct execution through integrator anyway
                result = execute_roman_command_full(f"/{command_name}", target, focus_tags)
            else:
                # Use dispatcher for full Roman routing
                result = self.dispatcher.dispatch_command(
                    command_name=command_name,
                    command_args={
                        'target': target,
                        'focus_tags': focus_tags
                    },
                    user_context=context or {}
                )
                
            # Format response
            return {
                'success': result.success,
                'command': command_name,
                'execution_time': result.execution_time if hasattr(result, 'execution_time') else 0,
                'agents_spawned': result.total_agents_spawned if hasattr(result, 'total_agents_spawned') else 0,
                'tokens_used': result.total_tokens_used if hasattr(result, 'total_tokens_used') else 0,
                'intelligence_layers': len(result.intelligence_loaded.get('required_layers', [])) if hasattr(result, 'intelligence_loaded') else 0,
                'recommendations': result.recommendations if hasattr(result, 'recommendations') else [],
                'error': result.error if hasattr(result, 'error') else result.error_message if hasattr(result, 'error_message') else ""
            }
            
        except Exception as e:
            logger.error(f"Command execution failed: {e}")
            return {
                'success': False,
                'command': command_string,
                'error': str(e)
            }
            
    def get_system_status(self) -> Dict[str, Any]:
        """Get Roman system status"""
        integrator_status = self.integrator.get_system_status()
        dispatcher_health = self.dispatcher.get_system_health()
        smart_loader_status = self.smart_loader.get_active_intelligence_summary()
        
        return {
            'roman_integration': integrator_status,
            'command_dispatcher': dispatcher_health,
            'smart_module_loading': smart_loader_status
        }


# Global launcher instance
_launcher: Optional[RomanCommandLauncher] = None

def get_launcher() -> RomanCommandLauncher:
    """Get global launcher instance"""
    global _launcher
    if _launcher is None:
        _launcher = RomanCommandLauncher()
    return _launcher


def launch_roman_command(command_string: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Launch a Roman command - main entry point for Claude
    
    Args:
        command_string: Full command string like "/analyze src/ --focus security"
        context: Additional execution context
        
    Returns:
        Execution result dictionary
    """
    launcher = get_launcher()
    return launcher.execute_command(command_string, context)


def main():
    """Command line interface for testing"""
    parser = argparse.ArgumentParser(description='Roman Command Launcher')
    parser.add_argument('command', nargs='*', help='Command to execute')
    parser.add_argument('--status', action='store_true', help='Show system status')
    parser.add_argument('--test', action='store_true', help='Run test suite')
    
    args = parser.parse_args()
    
    launcher = get_launcher()
    
    if args.status:
        status = launcher.get_system_status()
        print("Roman System Status:")
        print("=" * 50)
        for category, info in status.items():
            print(f"\n{category}:")
            if isinstance(info, dict):
                for key, value in info.items():
                    print(f"  {key}: {value}")
            else:
                print(f"  {info}")
                
    elif args.test:
        print("Running Roman command tests...")
        print("=" * 50)
        
        # Test commands
        test_commands = [
            "/analyze security issues",
            "/generate-prp 'user authentication system'",
            "/implement user management --type feature",
            "/test src/ --type unit"
        ]
        
        for cmd in test_commands:
            print(f"\nTesting: {cmd}")
            result = launcher.execute_command(cmd)
            print(f"Success: {result['success']}")
            if result.get('error'):
                print(f"Error: {result['error']}")
            else:
                print(f"Agents: {result.get('agents_spawned', 0)}")
                print(f"Tokens: {result.get('tokens_used', 0)}")
                
    elif args.command:
        # Join all command parts since we changed nargs to '*'
        full_command = " ".join(args.command) if isinstance(args.command, list) else args.command
        
        # Debug: Print the raw command
        print(f"DEBUG: Raw command received: {full_command}")
        print(f"DEBUG: sys.argv: {sys.argv}")
        
        # Extract the actual command from the string
        # Look for the pattern /command_name
        import re
        command_match = re.search(r'(/\w+[-\w]*.*)', full_command)
        if command_match:
            actual_command = command_match.group(1)
            print(f"DEBUG: Extracted command: {actual_command}")
        else:
            actual_command = full_command
            
        result = launcher.execute_command(actual_command)
        
        print(f"🚀 Roman Command Execution Results:")
        print(f"   ✅ Success: {result['success']}")
        print(f"   🤖 Agents Deployed: {result.get('agents_spawned', 0)}")
        print(f"   🧠 Intelligence Layers: {result.get('intelligence_layers', 0)}")
        print(f"   ⚡ Token Usage: {result.get('tokens_used', 0)} tokens")
        print(f"   ⏱️ Execution Time: {result.get('execution_time', 0):.2f}s")
        
        if result.get('recommendations'):
            print("   💡 Recommendations:")
            for rec in result['recommendations']:
                print(f"      {rec}")
                
        if result.get('error'):
            print(f"   ❌ Error: {result['error']}")
            
    else:
        parser.print_help()


if __name__ == "__main__":
    main()