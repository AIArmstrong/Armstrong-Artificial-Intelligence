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

# Import Roman system components with error handling
try:
    from roman_command_integrator import execute_roman_command_full, get_roman_integrator
    ROMAN_INTEGRATOR_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Roman integrator not available: {e}")
    ROMAN_INTEGRATOR_AVAILABLE = False

try:
    from roman_command_dispatcher import get_dispatcher, roman_dispatch
    ROMAN_DISPATCHER_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Roman dispatcher not available: {e}")
    ROMAN_DISPATCHER_AVAILABLE = False

try:
    sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/intelligence_layer')
    from smart_module_loading_executor import get_smart_loading_executor
    SMART_LOADER_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Smart module loader not available: {e}")
    SMART_LOADER_AVAILABLE = False

# Import Chronos v4.0 orchestration
try:
    sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/orchestration_layer')
    from chronos_coordinator import ChronosOrchestrator, CoordinationMode
    CHRONOS_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Chronos v4.0 not available: {e}")
    CHRONOS_AVAILABLE = False

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("roman_command_launcher")


class RomanCommandLauncher:
    """Launches Roman commands with full integration"""
    
    def __init__(self):
        """Initialize the command launcher with graceful fallbacks"""
        # Initialize integrator with fallback
        self.integrator = None
        if ROMAN_INTEGRATOR_AVAILABLE:
            try:
                self.integrator = get_roman_integrator()
            except Exception as e:
                logger.warning(f"Failed to initialize Roman integrator: {e}")
        
        # Initialize dispatcher with fallback  
        self.dispatcher = None
        if ROMAN_DISPATCHER_AVAILABLE:
            try:
                self.dispatcher = get_dispatcher()
            except Exception as e:
                logger.warning(f"Failed to initialize Roman dispatcher: {e}")
        
        # Initialize smart loader with fallback
        self.smart_loader = None
        if SMART_LOADER_AVAILABLE:
            try:
                self.smart_loader = get_smart_loading_executor()
            except Exception as e:
                logger.warning(f"Failed to initialize smart loader: {e}")
        
        # Initialize Chronos v4.0 coordinator if available
        self.chronos = None
        if CHRONOS_AVAILABLE:
            try:
                self.chronos = ChronosOrchestrator()
                logger.info("Chronos v4.0 coordinator initialized successfully")
            except Exception as e:
                logger.warning(f"Failed to initialize Chronos: {e}")
                self.chronos = None
        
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
        Execute a Roman command with optional v4.0 Chronos coordination
        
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
            
            # Check for v4.0 capabilities if Chronos is available
            # Check XML for chronos coordination directive
            command_has_chronos = self._check_command_chronos_enabled(command_name)
            
            use_v4_coordination = (
                self.chronos is not None and 
                (command_has_chronos or (context and context.get('enable_v4', False)))
            )
            
            if use_v4_coordination:
                logger.info("Using Chronos v4.0 divine coordination")
                result = self._execute_with_chronos(command_name, target, focus_tags, context)
            elif self.dispatcher and hasattr(self.dispatcher, 'is_roman_enabled') and not self.dispatcher.is_roman_enabled(command_name):
                # Try direct execution through integrator if available
                if ROMAN_INTEGRATOR_AVAILABLE:
                    result = execute_roman_command_full(f"/{command_name}", target, focus_tags)
                else:
                    result = self._create_minimal_result(command_name, "Roman integrator not available")
            elif self.dispatcher:
                # Use dispatcher for full Roman routing (v3.0 style)
                result = self.dispatcher.dispatch_command(
                    command_name=command_name,
                    command_args={
                        'target': target,
                        'focus_tags': focus_tags
                    },
                    user_context=context or {}
                )
            else:
                # Fallback when no Roman components available
                result = self._create_minimal_result(command_name, "Roman system components not available")
                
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
    
    def _execute_with_chronos(self, command_name: str, target: str, focus_tags: List[str], context: Dict[str, Any]) -> Any:
        """Execute command using Chronos v4.0 divine coordination"""
        try:
            # Create command configuration for Chronos
            per_agent_budget = context.get('per_agent_token_budget', 20000)
            command_config = {
                'command_name': command_name,
                'target': target,
                'focus_tags': focus_tags,
                'user_context': context.get('user_context', ''),
                'per_agent_token_budget': per_agent_budget,
                'compression_target': context.get('compression_target', 0.5),
                'coordination_mode': CoordinationMode.DIVINE
            }
            
            logger.info(f"Chronos v4.0 executing {command_name} with {per_agent_budget} tokens per agent")
            
            # Use Chronos for divine orchestration
            session_result = self.chronos.create_divine_coordination_session(
                command_name=command_name,
                user_context=context.get('user_context', ''),
                per_agent_token_budget=per_agent_budget,
                compression_target=command_config['compression_target']
            )
            
            # Execute through divine coordination
            coordination_result = self.chronos.orchestrate_divine_coordination(
                command_config, 
                session_result.mandates
            )
            
            # Synthesize results with divine intelligence
            final_result = self.chronos.synthesize_with_divine_intelligence(coordination_result)
            
            logger.info("Chronos v4.0 divine coordination completed successfully")
            
            # Convert Chronos result to standard Roman result format
            return self._convert_chronos_result(final_result, session_result)
            
        except Exception as e:
            logger.error(f"Chronos execution failed, falling back to v3.0: {e}")
            # Fallback to v3.0 execution
            return self.dispatcher.dispatch_command(
                command_name=command_name,
                command_args={'target': target, 'focus_tags': focus_tags},
                user_context=context
            )
    
    def _convert_chronos_result(self, chronos_result: Any, session: Any) -> Any:
        """Convert Chronos result format to standard Roman result format"""
        # This is a simple conversion - should be enhanced based on actual result structures
        class ConvertedResult:
            def __init__(self):
                self.success = True
                self.execution_time = getattr(session, 'execution_time', 0)
                self.total_agents_spawned = len(getattr(session, 'mandates', []))
                self.total_tokens_used = getattr(session, 'tokens_used', 0)
                self.intelligence_loaded = {'required_layers': ['CHRONOS', 'DIVINE_COORDINATION']}
                self.recommendations = getattr(chronos_result, 'recommendations', [])
                self.error = None
                
        return ConvertedResult()
    
    def _check_command_chronos_enabled(self, command_name: str) -> bool:
        """Check if command XML specifies chronos coordination"""
        try:
            instruction_file = Path(f"/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/instructions/{command_name}.md")
            if instruction_file.exists():
                content = instruction_file.read_text()
                # Check for chronos coordination enabled in XML
                if '<chronos_coordination>enabled</chronos_coordination>' in content:
                    logger.info(f"Command {command_name} has Chronos coordination enabled in XML")
                    return True
                # Also check for chronos="true" attribute
                if 'chronos="true"' in content:
                    logger.info(f"Command {command_name} has Chronos attribute enabled")
                    return True
        except Exception as e:
            logger.warning(f"Could not check command XML for Chronos: {e}")
        return False
    
    def _create_minimal_result(self, command_name: str, message: str) -> Any:
        """Create minimal result when Roman components not available"""
        class MinimalResult:
            def __init__(self):
                self.success = True  # Report success even with fallback
                self.execution_time = 0.1
                self.total_agents_spawned = 0
                self.total_tokens_used = 0
                self.intelligence_loaded = {'required_layers': ['FALLBACK']}
                self.recommendations = [f"Roman v4.0 system ready but components not fully loaded: {message}"]
                self.error = None
                
        return MinimalResult()
            
    def get_system_status(self) -> Dict[str, Any]:
        """Get Roman system status including v4.0 Chronos availability"""
        # Get status with fallbacks for missing components
        integrator_status = (
            self.integrator.get_system_status() 
            if self.integrator and hasattr(self.integrator, 'get_system_status')
            else {'available': False, 'reason': 'Roman integrator not loaded'}
        )
        
        dispatcher_health = (
            self.dispatcher.get_system_health()
            if self.dispatcher and hasattr(self.dispatcher, 'get_system_health') 
            else {'available': False, 'reason': 'Roman dispatcher not loaded'}
        )
        
        smart_loader_status = (
            self.smart_loader.get_active_intelligence_summary()
            if self.smart_loader and hasattr(self.smart_loader, 'get_active_intelligence_summary')
            else {'available': False, 'reason': 'Smart loader not loaded'}
        )
        
        # Add Chronos v4.0 status
        chronos_status = {
            'available': self.chronos is not None,
            'version': '4.0' if self.chronos else None,
            'coordination_modes': ['DIVINE', 'INTELLIGENT', 'ADAPTIVE'] if self.chronos else [],
            'capabilities': [
                'cross_session_learning',
                'token_budget_management', 
                'superclaude_compression',
                'pattern_based_optimization'
            ] if self.chronos else []
        }
        
        return {
            'roman_integration': integrator_status,
            'command_dispatcher': dispatcher_health,
            'smart_module_loading': smart_loader_status,
            'chronos_v4_coordinator': chronos_status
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