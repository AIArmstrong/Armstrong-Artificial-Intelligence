"""
Roman Command Execution Validation Agent

This agent performs comprehensive validation of the Roman Command System's 
end-to-end execution capabilities, specifically testing the /implement command
with all 10 steps and prerequisite validations.

Author: AAI Validation Framework
Version: 1.0
Created: 2025-07-23
"""

import json
import time
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
import traceback

class RomanCommandExecutionValidationAgent:
    """
    Specialized agent for validating Roman Command System end-to-end execution
    """
    
    def __init__(self):
        self.validation_results = {
            "agent_name": "Roman Command Execution Agent",
            "test_timestamp": time.time(),
            "tests_executed": [],
            "critical_findings": [],
            "success_metrics": {},
            "blocking_issues": [],
            "recommendations": []
        }
        self.logger = self._setup_logging()
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for validation tracking"""
        logger = logging.getLogger("roman_execution_validation_agent")
        logger.setLevel(logging.INFO)
        
        # Create file handler for validation logs
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/roman_execution_validation.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        handler = logging.FileHandler(log_file)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        return logger
        
    def execute_validation(self) -> Dict[str, Any]:
        """Execute comprehensive Roman Command System validation"""
        self.logger.info("Starting Roman Command Execution validation")
        
        try:
            # Test 1: Roman Command Launcher Integration
            self._test_roman_launcher_integration()
            
            # Test 2: Instruction File Loading and Parsing
            self._test_instruction_file_parsing()
            
            # Test 3: System Initialization Prerequisites
            self._test_system_initialization_prerequisites()
            
            # Test 4: Step Execution Flow (All 10 Steps)
            self._test_step_execution_flow()
            
            # Test 5: Context Variable State Management
            self._test_context_variable_management()
            
            # Test 6: Blocking Validation System
            self._test_blocking_validation_system()
            
            # Test 7: OpenRouter Agent Integration
            self._test_openrouter_agent_integration()
            
            # Test 8: Error Recovery and Handling
            self._test_error_recovery_system()
            
            # Generate final assessment
            self._generate_final_assessment()
            
        except Exception as e:
            self.logger.error(f"Validation execution failed: {e}")
            self.validation_results["blocking_issues"].append({
                "category": "validation_framework_error",
                "message": f"Validation agent execution failed: {str(e)}",
                "traceback": traceback.format_exc()
            })
            
        return self.validation_results
        
    def _test_roman_launcher_integration(self):
        """Test Roman Command Launcher integration and availability"""
        test_name = "Roman Launcher Integration"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            # Check if roman_command_launcher exists and is importable
            launcher_path = Path("/mnt/c/Users/Brandon/AAI/brain/modules/roman_command_launcher.py")
            
            if not launcher_path.exists():
                self._add_critical_finding(
                    test_name, 
                    "CRITICAL: roman_command_launcher.py not found",
                    "Roman Command System cannot function without the launcher module"
                )
                return
                
            # Attempt to import the launcher
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            try:
                from roman_command_launcher import launch_roman_command
                self._add_success_metric(test_name, "Roman launcher module importable", True)
                
                # Test the function signature
                import inspect
                sig = inspect.signature(launch_roman_command)
                params = list(sig.parameters.keys())
                
                if 'command_string' in params:
                    self._add_success_metric(test_name, "Launcher function signature correct", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        "ISSUE: launch_roman_command missing command_string parameter",
                        "Function signature may have changed or be incorrect"
                    )
                    
            except ImportError as e:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Cannot import roman_command_launcher: {str(e)}",
                    "Roman Command System integration broken"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Roman launcher test failed: {str(e)}",
                "Unexpected error during launcher validation"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_instruction_file_parsing(self):
        """Test instruction file loading and XML parsing capabilities"""
        test_name = "Instruction File Parsing"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            # Check implement instruction file exists
            instruction_path = Path("/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md")
            
            if not instruction_path.exists():
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: implement.md instruction file not found",
                    "Roman Command System cannot execute without instruction file"
                )
                return
                
            # Read and validate instruction file structure
            with open(instruction_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Check for required XML structure
            required_elements = [
                "<roman_instruction>",
                "<ai_meta>",
                "<process_flow>",
                "<step number=\"1\"",
                "<step number=\"10\""
            ]
            
            missing_elements = []
            for element in required_elements:
                if element not in content:
                    missing_elements.append(element)
                    
            if missing_elements:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Missing XML elements: {', '.join(missing_elements)}",
                    "Instruction file structure is invalid"
                )
            else:
                self._add_success_metric(test_name, "XML structure valid", True)
                
            # Count steps in process flow
            step_count = content.count("<step number=")
            if step_count == 10:
                self._add_success_metric(test_name, "All 10 steps present", True)
            else:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Expected 10 steps, found {step_count}",
                    "Step count mismatch could cause execution issues"
                )
                
            # Check for prerequisite validation blocks
            if "claude_md_loaded" in content and "standards_loaded" in content:
                self._add_success_metric(test_name, "Prerequisites defined", True)
            else:
                self._add_critical_finding(
                    test_name,
                    "ISSUE: Missing critical prerequisite definitions",
                    "Prerequisite validation may not work correctly"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Instruction file test failed: {str(e)}",
                "Cannot validate instruction file structure"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_system_initialization_prerequisites(self):
        """Test system initialization prerequisite validation"""
        test_name = "System Initialization Prerequisites"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            # Import the execution controller
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            try:
                from roman_execution_controller import RomanExecutionController
                
                # Create test controller instance
                controller = RomanExecutionController(
                    command_name="validation_test",
                    instruction_file="/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md"
                )
                
                self._add_success_metric(test_name, "Execution controller instantiable", True)
                
                # Test prerequisite validation logic
                try:
                    # This should raise BlockingValidationError if files don't exist
                    init_result = controller._execute_system_initialization()
                    
                    if init_result:
                        self._add_success_metric(test_name, "System initialization successful", True)
                        
                        # Check if context variables were set
                        context = controller.execution_state
                        expected_vars = [
                            'claude_md_loaded', 
                            'standards_loaded', 
                            'dashboard_current',
                            'system_initialized'
                        ]
                        
                        missing_vars = []
                        for var in expected_vars:
                            if not context.get(var, False):
                                missing_vars.append(var)
                                
                        if missing_vars:
                            self._add_critical_finding(
                                test_name,
                                f"ISSUE: Missing context variables: {', '.join(missing_vars)}",
                                "Context variable setting incomplete"
                            )
                        else:
                            self._add_success_metric(test_name, "Context variables set correctly", True)
                    else:
                        self._add_critical_finding(
                            test_name,
                            "ISSUE: System initialization returned False",
                            "Prerequisites not met or validation failed"
                        )
                        
                except Exception as e:
                    if "BlockingValidationError" in str(type(e)):
                        self._add_success_metric(test_name, "Blocking validation working", True)
                        self.logger.info(f"Blocking validation correctly triggered: {str(e)}")
                    else:
                        self._add_critical_finding(
                            test_name,
                            f"ERROR: Unexpected error in initialization: {str(e)}",
                            "System initialization failing unexpectedly"
                        )
                        
            except ImportError as e:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Cannot import RomanExecutionController: {str(e)}",
                    "Core execution controller unavailable"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Prerequisites test failed: {str(e)}",
                "Cannot validate system initialization"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_step_execution_flow(self):
        """Test the 10-step execution flow logic"""
        test_name = "Step Execution Flow"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            from roman_execution_controller import RomanExecutionController
            
            # Create controller and load instruction file
            controller = RomanExecutionController(
                command_name="flow_test",
                instruction_file="/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md"
            )
            
            # Test instruction file loading
            load_success = controller.load_instruction_file()
            
            if not load_success:
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: Cannot load instruction file",
                    "Step execution cannot proceed without instructions"
                )
                return
                
            self._add_success_metric(test_name, "Instruction file loaded", True)
            
            # Check that steps were parsed correctly
            step_count = len(controller.steps)
            if step_count == 10:
                self._add_success_metric(test_name, "All 10 steps parsed", True)
            else:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Expected 10 steps, parsed {step_count}",
                    "Step parsing incomplete or incorrect"
                )
                
            # Validate step structure
            if controller.steps:
                first_step = controller.steps[0]
                required_attributes = ['step_id', 'name', 'prerequisites', 'validation_level']
                
                missing_attrs = []
                for attr in required_attributes:
                    if not hasattr(first_step, attr):
                        missing_attrs.append(attr)
                        
                if missing_attrs:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: Step missing attributes: {', '.join(missing_attrs)}",
                        "Step configuration incomplete"
                    )
                else:
                    self._add_success_metric(test_name, "Step structure valid", True)
                    
                # Check for specific step names that are critical
                step_names = [step.name for step in controller.steps]
                critical_steps = [
                    "system_initialization",
                    "intelligence_layer_activation", 
                    "code_implementation",
                    "security_and_quality_validation"
                ]
                
                missing_critical_steps = []
                for critical_step in critical_steps:
                    if critical_step not in step_names:
                        missing_critical_steps.append(critical_step)
                        
                if missing_critical_steps:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: Missing critical steps: {', '.join(missing_critical_steps)}",
                        "Essential implementation steps not found"
                    )
                else:
                    self._add_success_metric(test_name, "Critical steps present", True)
                    
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Step flow test failed: {str(e)}",
                "Cannot validate step execution flow"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_context_variable_management(self):
        """Test context variable state management throughout execution"""
        test_name = "Context Variable Management"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            from roman_execution_controller import RomanExecutionController, StepConfig, ValidationRequirement, ValidationLevel
            
            # Create test controller
            controller = RomanExecutionController(
                command_name="context_test",
                instruction_file="/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md"
            )
            
            # Test initial execution state
            initial_state = controller.execution_state
            required_initial_keys = ['command', 'started_at', 'current_step', 'completed_steps', 'context']
            
            missing_keys = []
            for key in required_initial_keys:
                if key not in initial_state:
                    missing_keys.append(key)
                    
            if missing_keys:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Missing initial state keys: {', '.join(missing_keys)}",
                    "Execution state initialization incomplete"
                )
            else:
                self._add_success_metric(test_name, "Initial state structure valid", True)
                
            # Test context variable setting through _update_execution_state
            test_step = StepConfig(
                step_id="test_step",
                name="intelligence_layer_activation",
                description="Test step for context validation",
                prerequisites=[],
                validation_level=ValidationLevel.VERIFIED
            )
            
            # Simulate step completion
            test_result = {"test": "result"}
            controller._update_execution_state(test_step, test_result)
            
            # Check if intelligence_activated was set
            if controller.execution_state.get('intelligence_activated', False):
                self._add_success_metric(test_name, "Context variables set on step completion", True)
            else:
                self._add_critical_finding(
                    test_name,
                    "ISSUE: Context variables not set after step completion",
                    "State management not working correctly"
                )
                
            # Test prerequisite checking with context
            test_prereq = ValidationRequirement(
                name="test_prereq",
                condition="intelligence_activated == true",
                error_message="Test prerequisite",
                recovery_actions=["Test action"]
            )
            
            prereq_result = test_prereq.check(controller.execution_state)
            if prereq_result:
                self._add_success_metric(test_name, "Prerequisite validation using context", True)
            else:
                self._add_critical_finding(
                    test_name,
                    "ISSUE: Prerequisite validation not working with context",
                    "Context-based validation failing"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Context variable test failed: {str(e)}",
                "Cannot validate context management"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_blocking_validation_system(self):
        """Test blocking validation system and error handling"""
        test_name = "Blocking Validation System"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            from roman_execution_controller import ValidationRequirement, BlockingValidationError
            
            # Test blocking validation requirement
            blocking_req = ValidationRequirement(
                name="test_blocking",
                condition="nonexistent_variable == true",
                error_message="Test blocking error",
                recovery_actions=["Test recovery"],
                blocking=True
            )
            
            # This should return False for nonexistent variable
            result = blocking_req.check({})
            if not result:
                self._add_success_metric(test_name, "Blocking validation correctly fails", True)
            else:
                self._add_critical_finding(
                    test_name,
                    "ISSUE: Blocking validation incorrectly passed",
                    "Validation logic may be faulty"
                )
                
            # Test file existence validation (claude_md_loaded)
            claude_req = ValidationRequirement(
                name="claude_test",
                condition="claude_md_loaded",
                error_message="Claude.md test",
                recovery_actions=["Load Claude.md"]
            )
            
            # This should check actual file existence
            claude_result = claude_req.check({})
            if claude_result:
                self._add_success_metric(test_name, "File existence validation working", True)
            else:
                # Check if CLAUDE.md actually exists
                claude_path = Path("/mnt/c/Users/Brandon/AAI/brain/CLAUDE.md")
                if claude_path.exists():
                    self._add_critical_finding(
                        test_name,
                        "ISSUE: File exists but validation failed",
                        "File existence validation logic incorrect"
                    )
                else:
                    self._add_success_metric(test_name, "File absence correctly detected", True)
                    
            # Test standards_loaded validation
            standards_req = ValidationRequirement(
                name="standards_test",
                condition="standards_loaded",
                error_message="Standards test",
                recovery_actions=["Load standards"]
            )
            
            standards_result = standards_req.check({})
            if standards_result:
                self._add_success_metric(test_name, "Standards validation working", True)
            else:
                # Check if standards files actually exist
                standards_path = Path("/mnt/c/Users/Brandon/AAI/brain/standards")
                required_files = [
                    "command-protocols.md",
                    "validation-gates.md", 
                    "intelligence-defaults.md",
                    "error-templates.md"
                ]
                
                all_exist = all((standards_path / file).exists() for file in required_files)
                if all_exist:
                    self._add_critical_finding(
                        test_name,
                        "ISSUE: Standards files exist but validation failed",
                        "Standards validation logic incorrect"
                    )
                else:
                    missing = [f for f in required_files if not (standards_path / f).exists()]
                    self.logger.info(f"Standards validation correctly failed - missing: {missing}")
                    self._add_success_metric(test_name, "Standards absence correctly detected", True)
                    
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Blocking validation test failed: {str(e)}",
                "Cannot validate blocking system"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_openrouter_agent_integration(self):
        """Test OpenRouter agent integration capabilities"""
        test_name = "OpenRouter Agent Integration"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            # Check for OpenRouter bridge module
            bridge_path = Path("/mnt/c/Users/Brandon/AAI/brain/modules/roman_openrouter_bridge.py")
            
            if not bridge_path.exists():
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: roman_openrouter_bridge.py not found",
                    "OpenRouter agent integration unavailable"
                )
                return
                
            # Check for agent mapper
            mapper_path = Path("/mnt/c/Users/Brandon/AAI/brain/modules/roman_agent_mapper.py")
            
            if not mapper_path.exists():
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: roman_agent_mapper.py not found",
                    "Agent mapping system unavailable"
                )
                return
                
            # Check for ottomator-agents directory
            agents_path = Path("/mnt/c/Users/Brandon/AAI/ottomator-agents")
            
            if not agents_path.exists():
                self._add_critical_finding(
                    test_name,
                    "ISSUE: ottomator-agents directory not found",
                    "60+ agent ecosystem not deployed"
                )
            else:
                # Count available agents
                agent_dirs = [d for d in agents_path.iterdir() if d.is_dir()]
                agent_count = len(agent_dirs)
                
                if agent_count >= 4:  # At least the 4 mentioned in instructions
                    self._add_success_metric(test_name, f"Agent ecosystem available ({agent_count} agents)", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: Only {agent_count} agents found, expected 60+",
                        "Agent ecosystem incomplete"
                    )
                    
            # Check specific agents mentioned in instructions
            required_agents = [
                "genericsuite-app-maker-agent",
                "pydantic-github-agent", 
                "tech-stack-expert",
                "foundational-rag-agent"
            ]
            
            missing_agents = []
            for agent in required_agents:
                agent_path = agents_path / agent
                if not agent_path.exists():
                    missing_agents.append(agent)
                    
            if missing_agents:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Missing critical agents: {', '.join(missing_agents)}",
                    "Core agent set incomplete"
                )
            else:
                self._add_success_metric(test_name, "Critical agents present", True)
                
            # Test import capabilities
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            try:
                from roman_openrouter_bridge import spawn_openrouter_agent
                self._add_success_metric(test_name, "OpenRouter bridge importable", True)
            except ImportError as e:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Cannot import OpenRouter bridge: {str(e)}",
                    "Agent spawning functionality unavailable"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: OpenRouter integration test failed: {str(e)}",
                "Cannot validate agent integration"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_error_recovery_system(self):
        """Test error recovery and handling systems"""
        test_name = "Error Recovery System"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            import sys
            sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')
            
            from roman_execution_controller import BlockingValidationError, UserApprovalRequiredError
            
            # Test BlockingValidationError structure
            try:
                test_error = BlockingValidationError(
                    message="Test blocking error",
                    recovery_actions=["Action 1", "Action 2"],
                    validation_type="test_validation"
                )
                
                if hasattr(test_error, 'recovery_actions') and hasattr(test_error, 'validation_type'):
                    self._add_success_metric(test_name, "BlockingValidationError structure correct", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        "ISSUE: BlockingValidationError missing required attributes",
                        "Error handling structure incomplete"
                    )
                    
            except Exception as e:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Cannot create BlockingValidationError: {str(e)}",
                    "Error class definition broken"
                )
                
            # Test UserApprovalRequiredError structure
            try:
                approval_error = UserApprovalRequiredError(
                    message="Test approval error",
                    step_id="test_step",
                    approval_template="Test template"
                )
                
                if hasattr(approval_error, 'step_id') and hasattr(approval_error, 'approval_template'):
                    self._add_success_metric(test_name, "UserApprovalRequiredError structure correct", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        "ISSUE: UserApprovalRequiredError missing required attributes",
                        "Approval error handling incomplete"
                    )
                    
            except Exception as e:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Cannot create UserApprovalRequiredError: {str(e)}",
                    "Approval error class broken"
                )
                
            # Check for error recovery templates in instruction file
            instruction_path = Path("/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md")
            if instruction_path.exists():
                with open(instruction_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                if "<error_recovery>" in content:
                    self._add_success_metric(test_name, "Error recovery framework defined", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        "ISSUE: No error recovery framework in instructions",
                        "Error recovery may not be systematic"
                    )
                    
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Error recovery test failed: {str(e)}",
                "Cannot validate error handling"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _generate_final_assessment(self):
        """Generate final assessment of Roman Command System"""
        total_tests = len(self.validation_results["tests_executed"])
        total_success_metrics = len([m for m in self.validation_results["success_metrics"].values() if m])
        total_critical_findings = len(self.validation_results["critical_findings"])
        total_blocking_issues = len(self.validation_results["blocking_issues"])
        
        # Calculate success rate
        if total_tests > 0:
            success_rate = (total_tests - total_critical_findings) / total_tests * 100
        else:
            success_rate = 0
            
        # Generate overall status
        if total_blocking_issues > 0:
            overall_status = "❌ CRITICAL_FAILURE"
        elif total_critical_findings >= 3:
            overall_status = "⚠️ MAJOR_ISSUES"
        elif total_critical_findings > 0:
            overall_status = "🔶 MINOR_ISSUES"
        else:
            overall_status = "✅ VERIFIED"
            
        # Generate recommendations
        if total_critical_findings > 0:
            self.validation_results["recommendations"].extend([
                "Review and fix all critical findings before production use",
                "Implement missing validation components",
                "Test end-to-end execution with real command inputs"
            ])
        else:
            self.validation_results["recommendations"].extend([
                "Roman Command System appears functional for production use",
                "Consider performance testing under load",
                "Monitor execution logs for edge case handling"
            ])
            
        # Store final metrics
        self.validation_results["final_assessment"] = {
            "overall_status": overall_status,
            "success_rate": f"{success_rate:.1f}%",
            "total_tests": total_tests,
            "success_metrics": total_success_metrics,
            "critical_findings": total_critical_findings,
            "blocking_issues": total_blocking_issues,
            "validation_complete": True
        }
        
        self.logger.info(f"Validation complete: {overall_status} ({success_rate:.1f}% success rate)")
        
    def _add_success_metric(self, test_name: str, metric: str, value: Any):
        """Add a success metric to the validation results"""
        key = f"{test_name}: {metric}"
        self.validation_results["success_metrics"][key] = value
        
    def _add_critical_finding(self, test_name: str, finding: str, impact: str):
        """Add a critical finding to the validation results"""
        self.validation_results["critical_findings"].append({
            "test": test_name,
            "finding": finding,
            "impact": impact,
            "timestamp": time.time()
        })
        
    def get_validation_report(self) -> str:
        """Generate human-readable validation report"""
        report = []
        report.append("=" * 80)
        report.append("ROMAN COMMAND EXECUTION VALIDATION AGENT REPORT")
        report.append("=" * 80)
        report.append("")
        
        # Overall assessment
        if "final_assessment" in self.validation_results:
            assessment = self.validation_results["final_assessment"]
            report.append(f"Overall Status: {assessment['overall_status']}")
            report.append(f"Success Rate: {assessment['success_rate']}")
            report.append(f"Tests Executed: {assessment['total_tests']}")
            report.append("")
            
        # Success metrics
        if self.validation_results["success_metrics"]:
            report.append("✅ SUCCESS METRICS:")
            for metric, value in self.validation_results["success_metrics"].items():
                report.append(f"   ✅ {metric}: {value}")
            report.append("")
            
        # Critical findings
        if self.validation_results["critical_findings"]:
            report.append("❌ CRITICAL FINDINGS:")
            for finding in self.validation_results["critical_findings"]:
                report.append(f"   ❌ {finding['test']}: {finding['finding']}")
                report.append(f"      Impact: {finding['impact']}")
            report.append("")
            
        # Recommendations
        if self.validation_results["recommendations"]:
            report.append("💡 RECOMMENDATIONS:")
            for rec in self.validation_results["recommendations"]:
                report.append(f"   💡 {rec}")
            report.append("")
            
        report.append("=" * 80)
        
        return "\n".join(report)


# Testing function
def test_roman_command_execution_validation():
    """Test the Roman Command Execution Validation Agent"""
    agent = RomanCommandExecutionValidationAgent()
    results = agent.execute_validation()
    
    print(agent.get_validation_report())
    
    return results


if __name__ == "__main__":
    test_results = test_roman_command_execution_validation()
    print(f"\nValidation completed: {test_results['final_assessment']['overall_status']}")