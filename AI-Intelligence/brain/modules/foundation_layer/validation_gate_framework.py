"""
AAI Validation Gate Framework - Systematic validation checkpoint system

This module provides a comprehensive framework for validation gates that ensure
reliable command execution through systematic blocking points, user approval workflows,
and structured error handling.

Author: AAI Roman Command Upgrade PRP
Version: 1.0
Created: 2025-01-23
"""

import time
import logging
from typing import Dict, List, Optional, Any, Callable
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
import json


class GateType(Enum):
    """Types of validation gates"""
    SYSTEM_PREREQUISITE = "system_prerequisite"
    USER_SAFETY = "user_safety"
    QUALITY_GATE = "quality_gate"
    RESOURCE_PROTECTION = "resource_protection"
    COMPLETION_VERIFICATION = "completion_verification"


class ValidationLevel(Enum):
    """Validation severity levels"""
    BLOCKING = "blocking"      # Stop execution until resolved
    USER_APPROVAL = "user_approval"  # Require explicit user confirmation
    VERIFIED = "verified"      # Check and log but don't block
    WARNING = "warning"        # Generate warning but continue


@dataclass
class ValidationContext:
    """Context information for validation checks"""
    command_name: str
    step_id: str
    execution_state: Dict[str, Any]
    system_state: Dict[str, Any]
    user_input: Dict[str, Any] = field(default_factory=dict)
    timestamp: float = field(default_factory=time.time)


@dataclass
class ValidationCheck:
    """Individual validation check within a gate"""
    name: str
    description: str
    condition: Callable[[ValidationContext], bool]
    error_template: str
    recovery_actions: List[str]
    timeout: int = 30  # seconds
    
    def execute(self, context: ValidationContext) -> 'CheckResult':
        """Execute the validation check"""
        start_time = time.time()
        
        try:
            # Execute the condition check
            passed = self.condition(context)
            execution_time = time.time() - start_time
            
            return CheckResult(
                check_name=self.name,
                passed=passed,
                execution_time=execution_time,
                error_message="" if passed else self.error_template,
                recovery_actions=[] if passed else self.recovery_actions
            )
            
        except Exception as e:
            return CheckResult(
                check_name=self.name,
                passed=False,
                execution_time=time.time() - start_time,
                error_message=f"Validation check failed: {str(e)}",
                recovery_actions=["Check validation logic", "Verify system state"]
            )


@dataclass
class CheckResult:
    """Result of a validation check"""
    check_name: str
    passed: bool
    execution_time: float
    error_message: str = ""
    recovery_actions: List[str] = field(default_factory=list)
    details: Dict[str, Any] = field(default_factory=dict)


@dataclass
class GateResult:
    """Result of validation gate execution"""
    gate_name: str
    gate_type: GateType
    validation_level: ValidationLevel
    passed: bool
    blocked: bool = False
    requires_approval: bool = False
    check_results: List[CheckResult] = field(default_factory=list)
    error_message: str = ""
    recovery_actions: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    execution_time: float = 0.0
    timestamp: float = field(default_factory=time.time)


class ValidationGate:
    """
    Roman-style validation gate with systematic checkpoint control
    
    Provides structured validation with blocking behavior, error recovery,
    and comprehensive logging for reliable command execution.
    """
    
    def __init__(
        self,
        name: str,
        gate_type: GateType,
        validation_level: ValidationLevel,
        checks: List[ValidationCheck],
        description: str = "",
        approval_template: str = ""
    ):
        self.name = name
        self.gate_type = gate_type
        self.validation_level = validation_level
        self.checks = checks
        self.description = description
        self.approval_template = approval_template
        self.logger = self._setup_logging()
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for validation gate"""
        logger = logging.getLogger(f"validation_gate_{self.name}")
        logger.setLevel(logging.INFO)
        
        # Create file handler for validation logs
        log_file = Path(f"/mnt/c/Users/Brandon/AAI/brain/logs/validation_gates.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def validate(self, context: ValidationContext) -> GateResult:
        """
        Execute validation gate with all checks
        
        Args:
            context: Validation context with command and system state
            
        Returns:
            GateResult: Comprehensive result of gate validation
        """
        start_time = time.time()
        self.logger.info(f"Executing validation gate: {self.name}")
        
        check_results = []
        failed_checks = []
        warnings = []
        
        # Execute all validation checks
        for check in self.checks:
            result = check.execute(context)
            check_results.append(result)
            
            if not result.passed:
                failed_checks.append(result)
                self.logger.warning(f"Validation check failed: {check.name}")
            else:
                self.logger.info(f"Validation check passed: {check.name}")
                
        # Determine gate result based on validation level
        if failed_checks:
            return self._handle_failed_validation(
                check_results, failed_checks, time.time() - start_time
            )
        else:
            return GateResult(
                gate_name=self.name,
                gate_type=self.gate_type,
                validation_level=self.validation_level,
                passed=True,
                check_results=check_results,
                execution_time=time.time() - start_time
            )
            
    def _handle_failed_validation(
        self, 
        check_results: List[CheckResult], 
        failed_checks: List[CheckResult],
        execution_time: float
    ) -> GateResult:
        """Handle failed validation based on validation level"""
        
        if self.validation_level == ValidationLevel.BLOCKING:
            return self._create_blocking_result(check_results, failed_checks, execution_time)
            
        elif self.validation_level == ValidationLevel.USER_APPROVAL:
            return self._create_approval_result(check_results, failed_checks, execution_time)
            
        elif self.validation_level == ValidationLevel.VERIFIED:
            return self._create_verified_result(check_results, failed_checks, execution_time)
            
        else:  # WARNING
            return self._create_warning_result(check_results, failed_checks, execution_time)
            
    def _create_blocking_result(
        self, 
        check_results: List[CheckResult], 
        failed_checks: List[CheckResult],
        execution_time: float
    ) -> GateResult:
        """Create blocking validation result"""
        error_messages = [check.error_message for check in failed_checks]
        recovery_actions = []
        for check in failed_checks:
            recovery_actions.extend(check.recovery_actions)
            
        # Remove duplicates while preserving order
        recovery_actions = list(dict.fromkeys(recovery_actions))
        
        error_message = f"BLOCKING ERROR - {self.name}:\n" + "\n".join(f"- {msg}" for msg in error_messages)
        
        self.logger.error(f"Blocking validation failed: {self.name}")
        
        return GateResult(
            gate_name=self.name,
            gate_type=self.gate_type,
            validation_level=self.validation_level,
            passed=False,
            blocked=True,
            check_results=check_results,
            error_message=error_message,
            recovery_actions=recovery_actions,
            execution_time=execution_time
        )
        
    def _create_approval_result(
        self,
        check_results: List[CheckResult],
        failed_checks: List[CheckResult], 
        execution_time: float
    ) -> GateResult:
        """Create user approval required result"""
        self.logger.info(f"User approval required for: {self.name}")
        
        return GateResult(
            gate_name=self.name,
            gate_type=self.gate_type,
            validation_level=self.validation_level,
            passed=False,
            requires_approval=True,
            check_results=check_results,
            error_message=f"User approval required for: {self.name}",
            execution_time=execution_time
        )
        
    def _create_verified_result(
        self,
        check_results: List[CheckResult],
        failed_checks: List[CheckResult],
        execution_time: float
    ) -> GateResult:
        """Create verified validation result (log but don't block)"""
        warnings = [f"VERIFICATION FAILED: {check.error_message}" for check in failed_checks]
        
        self.logger.warning(f"Verification failed (non-blocking): {self.name}")
        
        return GateResult(
            gate_name=self.name,
            gate_type=self.gate_type,
            validation_level=self.validation_level,
            passed=True,  # Continue execution despite verification failure
            check_results=check_results,
            warnings=warnings,
            execution_time=execution_time
        )
        
    def _create_warning_result(
        self,
        check_results: List[CheckResult],
        failed_checks: List[CheckResult],
        execution_time: float
    ) -> GateResult:
        """Create warning validation result"""
        warnings = [f"WARNING: {check.error_message}" for check in failed_checks]
        
        self.logger.warning(f"Validation warnings for: {self.name}")
        
        return GateResult(
            gate_name=self.name,
            gate_type=self.gate_type,
            validation_level=self.validation_level,
            passed=True,  # Continue execution with warnings
            check_results=check_results,
            warnings=warnings,
            execution_time=execution_time
        )


class ValidationGateRegistry:
    """Registry for managing validation gates across the system"""
    
    def __init__(self):
        self.gates: Dict[str, ValidationGate] = {}
        self.gate_usage_stats: Dict[str, Dict[str, int]] = {}
        self.logger = self._setup_logging()
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for gate registry"""
        logger = logging.getLogger("validation_gate_registry")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/validation_registry.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def register_gate(self, gate: ValidationGate) -> None:
        """Register a validation gate"""
        self.gates[gate.name] = gate
        self.gate_usage_stats[gate.name] = {
            "executions": 0,
            "failures": 0,
            "blocks": 0,
            "approvals_required": 0
        }
        self.logger.info(f"Registered validation gate: {gate.name}")
        
    def get_gate(self, name: str) -> Optional[ValidationGate]:
        """Get validation gate by name"""
        return self.gates.get(name)
        
    def execute_gate(self, gate_name: str, context: ValidationContext) -> GateResult:
        """Execute validation gate and track statistics"""
        gate = self.gates.get(gate_name)
        if not gate:
            raise ValueError(f"Validation gate not found: {gate_name}")
            
        # Execute gate
        result = gate.validate(context)
        
        # Update statistics
        stats = self.gate_usage_stats[gate_name]
        stats["executions"] += 1
        
        if not result.passed:
            stats["failures"] += 1
            
        if result.blocked:
            stats["blocks"] += 1
            
        if result.requires_approval:
            stats["approvals_required"] += 1
            
        return result
        
    def get_gate_statistics(self) -> Dict[str, Dict[str, Any]]:
        """Get usage statistics for all gates"""
        stats = {}
        for gate_name, usage_stats in self.gate_usage_stats.items():
            gate = self.gates[gate_name]
            stats[gate_name] = {
                "gate_type": gate.gate_type.value,
                "validation_level": gate.validation_level.value,
                "usage_stats": usage_stats.copy(),
                "success_rate": (
                    (usage_stats["executions"] - usage_stats["failures"]) / usage_stats["executions"]
                    if usage_stats["executions"] > 0 else 0
                )
            }
        return stats


# Predefined validation checks for common AAI requirements
def create_claude_md_check() -> ValidationCheck:
    """Create validation check for Claude.md loading"""
    def check_claude_md(context: ValidationContext) -> bool:
        claude_md_path = Path("/mnt/c/Users/Brandon/AAI/brain/Claude.md")
        return claude_md_path.exists() and claude_md_path.stat().st_size > 0
        
    return ValidationCheck(
        name="claude_md_loaded",
        description="Verify Claude.md system brain is loaded",
        condition=check_claude_md,
        error_template="BLOCKING ERROR: Claude.md must be loaded before command execution",
        recovery_actions=[
            "Verify file exists at /mnt/c/Users/Brandon/AAI/brain/Claude.md",
            "Check file permissions and accessibility",
            "Reload from backup if corrupted",
            "Validate file content and structure"
        ]
    )


def create_standards_check() -> ValidationCheck:
    """Create validation check for standards loading"""
    def check_standards(context: ValidationContext) -> bool:
        standards_path = Path("/mnt/c/Users/Brandon/AAI/brain/standards")
        required_files = [
            "command-protocols.md",
            "validation-gates.md",
            "intelligence-defaults.md", 
            "error-templates.md",
            "execution-control.md"
        ]
        
        return all((standards_path / file).exists() for file in required_files)
        
    return ValidationCheck(
        name="standards_loaded",
        description="Verify all standards files are present and loaded",
        condition=check_standards,
        error_template="BLOCKING ERROR: Standards files missing or not loaded",
        recovery_actions=[
            "Verify brain/standards/ directory exists",
            "Check all required standards files are present",
            "Validate file contents and structure",
            "Reload standards files if corrupted"
        ]
    )


def create_dashboard_check() -> ValidationCheck:
    """Create validation check for dashboard currency"""
    def check_dashboard(context: ValidationContext) -> bool:
        dashboard_path = Path("/mnt/c/Users/Brandon/AAI/dashboards/status.md")
        if not dashboard_path.exists():
            return False
            
        # Check if dashboard is recent (< 5 minutes old)
        dashboard_age = time.time() - dashboard_path.stat().st_mtime
        return dashboard_age < 300  # 5 minutes
        
    return ValidationCheck(
        name="dashboard_current",
        description="Verify dashboard is current and up to date",
        condition=check_dashboard,
        error_template="BLOCKING ERROR: Dashboard must be current before new task execution",
        recovery_actions=[
            "Update /mnt/c/Users/Brandon/AAI/dashboards/status.md",
            "Log current task initiation with timestamp",
            "Verify dashboard reflects current system state"
        ]
    )


def create_user_requirements_check() -> ValidationCheck:
    """Create validation check for user requirements completeness"""
    def check_requirements(context: ValidationContext) -> bool:
        user_input = context.user_input
        required_fields = ["scope", "technical_requirements", "success_criteria"]
        return all(field in user_input and user_input[field] for field in required_fields)
        
    return ValidationCheck(
        name="user_requirements_complete",
        description="Verify user requirements are complete and detailed",
        condition=check_requirements,
        error_template="BLOCKING ERROR: Complete requirements needed before execution",
        recovery_actions=[
            "Gather detailed feature scope and functionality requirements",
            "Define technical requirements and constraints",
            "Specify success criteria and acceptance criteria",
            "Confirm integration requirements and dependencies"
        ]
    )


# Factory functions for creating standard validation gates
def create_system_prerequisites_gate() -> ValidationGate:
    """Create comprehensive system prerequisites validation gate"""
    return ValidationGate(
        name="system_prerequisites",
        gate_type=GateType.SYSTEM_PREREQUISITE,
        validation_level=ValidationLevel.BLOCKING,
        checks=[
            create_claude_md_check(),
            create_standards_check(),
            create_dashboard_check()
        ],
        description="Validate all system prerequisites are met before command execution"
    )


def create_user_approval_gate(operation_name: str, details: List[str]) -> ValidationGate:
    """Create user approval gate for high-impact operations"""
    def check_approval(context: ValidationContext) -> bool:
        # In real implementation, this would check for user approval
        # For now, assume approval is required
        return False
        
    approval_check = ValidationCheck(
        name="user_approval_required",
        description=f"User approval required for: {operation_name}",
        condition=check_approval,
        error_template=f"User approval required for: {operation_name}",
        recovery_actions=["Present operation details to user", "Wait for explicit approval"]
    )
    
    approval_template = f"""
I need your approval before proceeding with: {operation_name}

Details:
{chr(10).join(f"- {detail}" for detail in details)}

This operation will make significant changes to the system.
Please review and confirm by typing "approved" or provide feedback.
"""
    
    return ValidationGate(
        name=f"approval_{operation_name.lower().replace(' ', '_')}",
        gate_type=GateType.USER_SAFETY,
        validation_level=ValidationLevel.USER_APPROVAL,
        checks=[approval_check],
        description=f"User approval gate for {operation_name}",
        approval_template=approval_template
    )


def create_quality_gate(min_score: float, quality_type: str) -> ValidationGate:
    """Create quality validation gate"""
    def check_quality(context: ValidationContext) -> bool:
        # In real implementation, this would check actual quality metrics
        # For now, assume quality check is needed
        current_score = context.execution_state.get(f"{quality_type}_score", 0.0)
        return current_score >= min_score
        
    quality_check = ValidationCheck(
        name=f"{quality_type}_quality",
        description=f"Verify {quality_type} meets minimum quality threshold",
        condition=check_quality,
        error_template=f"BLOCKING ERROR: {quality_type} quality below threshold ({min_score*100}%)",
        recovery_actions=[
            f"Improve {quality_type} to meet quality standards",
            f"Review and enhance {quality_type} components",
            f"Validate {quality_type} against requirements"
        ]
    )
    
    return ValidationGate(
        name=f"{quality_type}_quality_gate",
        gate_type=GateType.QUALITY_GATE,
        validation_level=ValidationLevel.BLOCKING,
        checks=[quality_check],
        description=f"Quality gate for {quality_type} (minimum {min_score*100}%)"
    )


# Example usage and testing
def test_validation_framework():
    """Test the validation gate framework"""
    print("Testing AAI Validation Gate Framework...")
    
    # Create registry
    registry = ValidationGateRegistry()
    
    # Create and register gates
    system_gate = create_system_prerequisites_gate()
    registry.register_gate(system_gate)
    
    approval_gate = create_user_approval_gate("Code Deployment", [
        "Deploy new features to production",
        "Update system configurations",
        "Potential service interruption during deployment"
    ])
    registry.register_gate(approval_gate)
    
    quality_gate = create_quality_gate(0.90, "code")
    registry.register_gate(quality_gate)
    
    # Test execution
    context = ValidationContext(
        command_name="test-command",
        step_id="1",
        execution_state={"code_score": 0.95},
        system_state={"initialized": True}
    )
    
    # Execute system prerequisites gate
    result = registry.execute_gate("system_prerequisites", context)
    print(f"System prerequisites: {'PASSED' if result.passed else 'FAILED'}")
    if result.blocked:
        print(f"  Blocked: {result.error_message}")
        
    # Execute quality gate
    result = registry.execute_gate("code_quality_gate", context)
    print(f"Code quality gate: {'PASSED' if result.passed else 'FAILED'}")
    
    # Get statistics
    stats = registry.get_gate_statistics()
    print(f"Gate statistics: {len(stats)} gates executed")
    
    return registry


if __name__ == "__main__":
    test_registry = test_validation_framework()
    print("Validation Gate Framework test completed")