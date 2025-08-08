"""
Roman Validation System - Enhanced Blockers and Qualifiers for AAI

This module implements comprehensive validation gates, blockers, and qualifiers
to ensure the Roman Command System operates according to designed protocols.

Author: AAI Enhanced Implementation  
Version: 1.0
Created: 2025-01-23
"""

import os
import json
import logging
import time
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from pathlib import Path
from enum import Enum

# Import AAI components
try:
    import sys
    # Use configurable paths instead of hardcoded ones
    from roman_config import get_path_config
    path_config = get_path_config()
    sys.path.append(path_config.modules_path)
    
    from roman_model_selector import get_model_selector, ModelSpecification
    MODEL_SELECTOR_AVAILABLE = True
except ImportError:
    MODEL_SELECTOR_AVAILABLE = False
    print("⚠️ Model selector not available")


class ValidationLevel(Enum):
    """Validation levels for different gate types"""
    BLOCKING = "blocking"           # Must pass to continue
    USER_APPROVAL = "user_approval" # Requires user confirmation  
    VERIFIED = "verified"           # Must be verified but can warn
    WARNING = "warning"             # Generate warning only


@dataclass
class ValidationResult:
    """Result of a validation check"""
    passed: bool
    level: ValidationLevel
    message: str
    recovery_actions: List[str] = field(default_factory=list)
    details: Dict[str, Any] = field(default_factory=dict)


@dataclass 
class ValidationGate:
    """Definition of a validation gate"""
    name: str
    level: ValidationLevel
    condition: Callable[[], bool]
    error_message: str
    recovery_actions: List[str]
    timeout_seconds: int = 30


class RomanValidationSystem:
    """
    Comprehensive validation system for Roman Command execution
    
    Ensures proper tool usage, model selection, and protocol adherence
    through systematic validation gates and blockers.
    """
    
    def __init__(self):
        """Initialize validation system"""
        self.logger = self._setup_logging()
        self.validation_gates = self._initialize_validation_gates()
        self.validation_history = []
        
        # File content caching for performance
        self.file_cache = {}
        self.cache_timestamps = {}
        
        if MODEL_SELECTOR_AVAILABLE:
            self.model_selector = get_model_selector()
        else:
            self.model_selector = None
            
        self.logger.info("Roman Validation System initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for validation system"""
        logger = logging.getLogger("roman_validation_system")
        logger.setLevel(logging.INFO)
        
        # Use configurable log path
        from roman_config import get_roman_config
        config = get_roman_config()
        log_file = Path(config.get_log_file_path("roman_validation"))
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _initialize_validation_gates(self) -> Dict[str, ValidationGate]:
        """Initialize comprehensive validation gates"""
        
        gates = {}
        
        # SYSTEM PREREQUISITE GATES
        gates["claude_md_loaded"] = ValidationGate(
            name="Claude.md System Brain Loading",
            level=ValidationLevel.BLOCKING,
            condition=lambda: self._check_claude_md_loaded(),
            error_message="BLOCKING ERROR: Claude.md must be loaded before Roman command execution",
            recovery_actions=[
                f"Load {get_path_config().get_claude_md_path()}",
                "Verify system intelligence triggers are active",
                "Confirm smart module loading is operational"
            ]
        )
        
        gates["standards_loaded"] = ValidationGate(
            name="Roman Standards Loading",
            level=ValidationLevel.BLOCKING,
            condition=lambda: self._check_standards_loaded(),
            error_message="BLOCKING ERROR: Roman standards must be loaded for protocol adherence",
            recovery_actions=[
                f"Load {get_path_config().get_standards_file_path('command-protocols.md')}",
                f"Load {get_path_config().get_standards_file_path('validation-gates.md')}",
                f"Load {get_path_config().get_standards_file_path('intelligence-defaults.md')}",
                f"Load {get_path_config().get_standards_file_path('error-templates.md')}"
            ]
        )
        
        gates["dashboard_current"] = ValidationGate(
            name="Dashboard Currency Check",
            level=ValidationLevel.BLOCKING,
            condition=lambda: self._check_dashboard_currency(),
            error_message="BLOCKING ERROR: Dashboard must be current before new Roman operations",
            recovery_actions=[
                f"Update {get_path_config().get_dashboard_path('status')}",
                "Log current command execution initiation",
                "Verify dashboard reflects current system state"
            ]
        )
        
        # MODEL SELECTION VALIDATION GATES
        gates["model_selection_verified"] = ValidationGate(
            name="Intelligent Model Selection Verification",
            level=ValidationLevel.BLOCKING,
            condition=lambda: self._check_model_selection_system(),
            error_message="BLOCKING ERROR: Model selection system must be operational and using specialized models",
            recovery_actions=[
                "Verify roman_model_selector.py is loaded and functional",
                "Confirm agents are NOT using hardcoded gpt-4o-mini",
                "Validate specialized models are assigned per task type",
                "Check OpenRouter model availability"
            ]
        )
        
        gates["openrouter_agent_deployment"] = ValidationGate(
            name="OpenRouter Agent Deployment Verification", 
            level=ValidationLevel.BLOCKING,
            condition=lambda: self._check_openrouter_deployment(),
            error_message="BLOCKING ERROR: Must use OpenRouter agent deployment, not primitive Task tools",
            recovery_actions=[
                "Verify roman_openrouter_bridge.py is operational",
                "Confirm agents are deployed via spawn_openrouter_agent()",
                "Check that Task tool calls are NOT being used for agent deployment",
                "Validate 90%+ token savings are being achieved"
            ]
        )
        
        # TOOL USAGE VALIDATION GATES
        gates["proper_tool_usage"] = ValidationGate(
            name="Proper Tool Usage Enforcement",
            level=ValidationLevel.BLOCKING,
            condition=lambda: self._check_tool_usage_compliance(),
            error_message="BLOCKING ERROR: Must follow designed tool usage patterns from instructions",
            recovery_actions=[
                "Use Roman Command Launcher instead of direct execution",
                "Deploy ottomator-agents via OpenRouter bridge",
                "Follow brain/instructions/ XML workflow patterns",
                "Apply proper rate limiting and error recovery"
            ]
        )
        
        # QUALITY ASSURANCE GATES
        gates["confidence_threshold"] = ValidationGate(
            name="Confidence Threshold Validation",
            level=ValidationLevel.VERIFIED,
            condition=lambda: self._check_confidence_thresholds(),
            error_message="VERIFIED: Confidence scores must meet AAI quality standards (70-95%)",
            recovery_actions=[
                "Ensure all findings include confidence scores",
                "Validate confidence scores are in 70-95% range",
                "Apply uncertainty quantification for borderline results",
                "Use multiple agents for consensus on low-confidence findings"
            ]
        )
        
        gates["agent_specialization_match"] = ValidationGate(
            name="Agent Specialization Matching",
            level=ValidationLevel.VERIFIED,
            condition=lambda: self._check_agent_specialization(),
            error_message="VERIFIED: Agents must be properly matched to their specialization areas",
            recovery_actions=[
                "Verify foundational-rag-agent is used for RAG tasks",
                "Confirm security agents handle security analysis",
                "Ensure research agents perform research tasks",
                "Validate architectural agents handle design decisions"
            ]
        )
        
        return gates
        
    def _check_claude_md_loaded(self) -> bool:
        """Check if Claude.md is properly loaded"""
        from roman_config import get_roman_config
        config = get_roman_config()
        claude_md_path = Path(config.get_claude_md_path())
        
        if not claude_md_path.exists():
            return False
            
        # Check if content is accessible and contains key markers
        try:
            content = self._get_cached_file_content(claude_md_path)
            required_markers = [
                "AAI MASTER BRAIN",
                "Research Engine",
                "Smart Module Loading",
                "Intelligence Feature Matrix"
            ]
            
            return all(marker in content for marker in required_markers)
        except Exception:
            return False
            
    def _check_standards_loaded(self) -> bool:
        """Check if Roman standards are properly loaded"""
        from roman_config import get_path_config
        config = get_path_config()
        standards_dir = Path(config.standards_path)
        
        required_standards = [
            "command-protocols.md",
            "validation-gates.md", 
            "intelligence-defaults.md",
            "error-templates.md"
        ]
        
        # Check existence with caching optimization
        for standard in required_standards:
            standard_path = standards_dir / standard
            if not self._is_file_accessible(standard_path):
                return False
        
        return True
        
    def _check_dashboard_currency(self) -> bool:
        """Check if dashboard is current (updated within 5 minutes)"""
        from roman_config import get_roman_config
        config = get_roman_config()
        dashboard_path = Path(config.get_dashboard_path("status"))
        
        if not dashboard_path.exists():
            return False
            
        try:
            stat = dashboard_path.stat()
            last_modified = stat.st_mtime
            current_time = time.time()
            
            # Check if updated within 5 minutes (300 seconds)
            return (current_time - last_modified) < 300
        except Exception:
            return False
            
    def _check_model_selection_system(self) -> bool:
        """Check if intelligent model selection is operational"""
        if not MODEL_SELECTOR_AVAILABLE:
            return False
            
        try:
            # Test model selector functionality
            if self.model_selector:
                test_spec = self.model_selector.select_model_for_agent(
                    "foundational-rag-agent", 
                    "analyze", 
                    ["#architecture"]
                )
                # Verify it's not using default gpt-4o-mini for specialized tasks
                return test_spec.model_name != "openai/gpt-4o-mini"
            return False
        except Exception as e:
            self.logger.error(f"Model selection system check failed: {e}")
            return False
            
    def _check_openrouter_deployment(self) -> bool:
        """Check if OpenRouter deployment system is functional"""
        try:
            # Check if roman_openrouter_bridge is available
            import roman_openrouter_bridge
            bridge = roman_openrouter_bridge.get_openrouter_bridge()
            
            # Verify bridge is operational
            stats = bridge.get_usage_stats()
            return stats.get('openrouter_available', False)
        except Exception as e:
            self.logger.error(f"OpenRouter deployment check failed: {e}")
            return False
            
    def _check_tool_usage_compliance(self) -> bool:
        """Check if tools are being used according to design"""
        try:
            # Check if Roman system components are being used properly
            from roman_openrouter_bridge import get_openrouter_bridge
            from roman_agent_mapper import get_agent_mapper
            
            # Verify OpenRouter bridge is operational
            bridge = get_openrouter_bridge()
            if not hasattr(bridge, 'batch_spawn_agents'):
                self.logger.warning("OpenRouter bridge missing required methods")
                return False
                
            # Verify agent mapper is functional
            mapper = get_agent_mapper()
            if len(mapper.ottomator_agents) == 0:
                self.logger.warning("Agent mapper has no agents loaded")
                return False
                
            # Check recent usage logs for proper tool patterns
            from roman_config import get_roman_config
            config = get_roman_config()
            log_path = Path(config.get_log_file_path("roman_execution"))
            if log_path.exists():
                recent_logs = self._get_cached_file_content(log_path, max_age=60).split('\n')[-100:]  # Last 100 lines
                openrouter_usage = sum(1 for line in recent_logs if 'spawn_openrouter_agent' in line)
                task_tool_usage = sum(1 for line in recent_logs if 'Task tool call' in line)
                
                # Prefer OpenRouter over Task tools (should be 80%+ OpenRouter)
                if openrouter_usage + task_tool_usage > 0:
                    openrouter_ratio = openrouter_usage / (openrouter_usage + task_tool_usage)
                    if openrouter_ratio < 0.8:
                        self.logger.warning(f"Tool usage ratio concerning: {openrouter_ratio:.1%} OpenRouter")
                        return False
                        
            return True
            
        except Exception as e:
            self.logger.error(f"Tool usage compliance check failed: {e}")
            return False
        
    def _check_confidence_thresholds(self) -> bool:
        """Check if confidence scoring is being applied correctly"""
        try:
            # Check recent execution logs for confidence scoring patterns
            from roman_config import get_roman_config
            config = get_roman_config()
            log_paths = [
                Path(config.get_log_file_path("roman_execution")),
                Path(config.get_log_file_path("roman_agent_mapper")),
                Path(config.get_log_file_path("roman_validation"))
            ]
            
            confidence_scores_found = []
            
            for log_path in log_paths:
                if log_path.exists():
                    content = self._get_cached_file_content(log_path, max_age=60)  # Cache for 1 minute
                    
                    # Look for confidence score patterns (70-95% range)
                    import re
                    confidence_pattern = r'confidence[\s:]+([0-9]+(?:\.[0-9]+)?)[%]?'
                    matches = re.findall(confidence_pattern, content, re.IGNORECASE)
                    
                    for match in matches:
                        score = float(match)
                        if score > 1.0:  # Convert percentages
                            score = score / 100.0
                        confidence_scores_found.append(score)
            
            if not confidence_scores_found:
                self.logger.warning("No confidence scores found in recent execution logs")
                return False
                
            # Validate confidence scores are in AAI range (70-95%)
            valid_scores = [s for s in confidence_scores_found if 0.70 <= s <= 0.95]
            if len(valid_scores) < len(confidence_scores_found) * 0.8:
                self.logger.warning(f"Only {len(valid_scores)}/{len(confidence_scores_found)} confidence scores in valid range")
                return False
                
            return True
            
        except Exception as e:
            self.logger.error(f"Confidence threshold check failed: {e}")
            return False
        
    def _check_agent_specialization(self) -> bool:
        """Check if agents are properly matched to specializations"""
        try:
            from roman_agent_mapper import get_agent_mapper
            from roman_model_selector import get_model_selector
            
            mapper = get_agent_mapper()
            model_selector = get_model_selector()
            
            # Validate agent-to-specialization mappings
            specialization_checks = {
                "foundational-rag-agent": ["#architecture", "#research", "#analysis"],
                "agentic-rag-knowledge-graph": ["#architecture", "#security", "#analysis"],
                "pydantic-ai-advanced-researcher": ["#research", "#documentation"],
                "r1-distill-rag": ["#testing", "#quality", "#reasoning"],
                "tech-stack-expert": ["#architecture", "#implementation"],
                "genericsuite-app-maker-agent": ["#implementation", "#code-generation"]
            }
            
            for agent_name, expected_tags in specialization_checks.items():
                if agent_name in mapper.ottomator_agents:
                    agent = mapper.ottomator_agents[agent_name]
                    
                    # Check if agent has expected specialization tags
                    tag_overlap = len(set(agent.tags) & set(expected_tags))
                    if tag_overlap == 0:
                        self.logger.warning(f"Agent {agent_name} missing expected specialization tags")
                        return False
                        
                    # Verify model selector gives appropriate models
                    model_spec = model_selector.select_model_for_agent(agent_name, "analyze", expected_tags)
                    if model_spec.model_name == "openai/gpt-4o-mini" and agent_name != "genericsuite-app-maker-agent":
                        # Most specialized agents should not default to gpt-4o-mini
                        self.logger.warning(f"Specialized agent {agent_name} defaulting to gpt-4o-mini")
                        return False
                        
            return True
            
        except Exception as e:
            self.logger.error(f"Agent specialization check failed: {e}")
            return False
        
    def validate_pre_execution(self, command_name: str, context: Dict[str, Any]) -> List[ValidationResult]:
        """
        Run comprehensive pre-execution validation
        
        Args:
            command_name: Name of command being executed
            context: Execution context
            
        Returns:
            List[ValidationResult]: All validation results
        """
        
        self.logger.info(f"Running pre-execution validation for command: {command_name}")
        
        results = []
        
        # Run all validation gates
        for gate_name, gate in self.validation_gates.items():
            start_time = time.time()
            
            try:
                passed = gate.condition()
                execution_time = time.time() - start_time
                
                result = ValidationResult(
                    passed=passed,
                    level=gate.level,
                    message=gate.error_message if not passed else f"✅ {gate.name} passed",
                    recovery_actions=gate.recovery_actions if not passed else [],
                    details={
                        "gate_name": gate_name,
                        "execution_time": execution_time,
                        "command": command_name
                    }
                )
                
                results.append(result)
                
                # Log result
                status = "PASSED" if passed else "FAILED"
                self.logger.info(f"Validation gate {gate_name}: {status} ({execution_time:.3f}s)")
                
                if not passed and gate.level == ValidationLevel.BLOCKING:
                    self.logger.error(f"BLOCKING validation failed: {gate_name}")
                    
            except Exception as e:
                self.logger.error(f"Validation gate {gate_name} threw exception: {e}")
                result = ValidationResult(
                    passed=False,
                    level=gate.level,
                    message=f"Validation gate {gate_name} failed with exception: {e}",
                    recovery_actions=["Fix validation gate implementation", "Check system dependencies"],
                    details={"gate_name": gate_name, "exception": str(e)}
                )
                results.append(result)
                
        # Store validation history
        self.validation_history.append({
            "timestamp": time.time(),
            "command": command_name,
            "results": [{"gate": r.details.get("gate_name"), "passed": r.passed} for r in results]
        })
        
        return results
        
    def _get_cached_file_content(self, file_path: Path, max_age: int = 300) -> str:
        """
        Get file content with caching to improve performance
        
        Args:
            file_path: Path to file
            max_age: Maximum cache age in seconds (default 5 minutes)
            
        Returns:
            str: File content
        """
        file_key = str(file_path)
        current_time = time.time()
        
        # Check if we have cached content that's still valid
        if (file_key in self.file_cache and 
            file_key in self.cache_timestamps and
            current_time - self.cache_timestamps[file_key] < max_age):
            
            # Also check if file hasn't been modified since cache
            try:
                file_mtime = file_path.stat().st_mtime
                if file_mtime <= self.cache_timestamps[file_key]:
                    return self.file_cache[file_key]
            except OSError:
                # File might not exist anymore, remove from cache
                self._remove_from_cache(file_key)
                raise FileNotFoundError(f"File not found: {file_path}")
        
        # Read file and cache content
        try:
            content = file_path.read_text(encoding='utf-8')
            self.file_cache[file_key] = content
            self.cache_timestamps[file_key] = current_time
            
            # Limit cache size to prevent memory issues
            self._cleanup_cache(max_entries=50)
            
            return content
            
        except Exception as e:
            self.logger.error(f"Failed to read file {file_path}: {e}")
            raise
            
    def _is_file_accessible(self, file_path: Path) -> bool:
        """
        Check if file is accessible with caching
        
        Args:
            file_path: Path to check
            
        Returns:
            bool: True if file is accessible
        """
        file_key = f"access_{file_path}"
        current_time = time.time()
        
        # Check cache first (shorter TTL for existence checks)
        if (file_key in self.file_cache and 
            file_key in self.cache_timestamps and
            current_time - self.cache_timestamps[file_key] < 60):  # 1 minute cache
            return self.file_cache[file_key]
        
        # Check file accessibility
        try:
            is_accessible = file_path.exists() and file_path.is_file() and os.access(file_path, os.R_OK)
            
            # Cache the result
            self.file_cache[file_key] = is_accessible
            self.cache_timestamps[file_key] = current_time
            
            return is_accessible
            
        except Exception as e:
            self.logger.warning(f"Error checking file accessibility {file_path}: {e}")
            return False
            
    def _remove_from_cache(self, file_key: str) -> None:
        """Remove entry from cache"""
        self.file_cache.pop(file_key, None)
        self.cache_timestamps.pop(file_key, None)
        
    def _cleanup_cache(self, max_entries: int = 50) -> None:
        """Clean up cache to prevent memory bloat"""
        if len(self.file_cache) <= max_entries:
            return
            
        # Remove oldest entries
        sorted_entries = sorted(self.cache_timestamps.items(), key=lambda x: x[1])
        entries_to_remove = len(self.file_cache) - max_entries
        
        for file_key, _ in sorted_entries[:entries_to_remove]:
            self._remove_from_cache(file_key)
            
        self.logger.info(f"Cleaned up {entries_to_remove} cache entries")
        
    def clear_cache(self) -> None:
        """Clear all cached content"""
        self.file_cache.clear()
        self.cache_timestamps.clear()
        self.logger.info("Validation cache cleared")
        
    def get_cache_stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        return {
            "cached_files": len(self.file_cache),
            "cache_size_bytes": sum(len(content.encode('utf-8')) if isinstance(content, str) else 0 
                                   for content in self.file_cache.values()),
            "oldest_entry_age": min(time.time() - ts for ts in self.cache_timestamps.values()) 
                               if self.cache_timestamps else 0,
            "newest_entry_age": max(time.time() - ts for ts in self.cache_timestamps.values()) 
                               if self.cache_timestamps else 0
        }
        
    def check_blocking_failures(self, validation_results: List[ValidationResult]) -> List[ValidationResult]:
        """
        Check for blocking validation failures
        
        Args:
            validation_results: Results from validation
            
        Returns:
            List[ValidationResult]: Only blocking failures
        """
        
        blocking_failures = [
            result for result in validation_results 
            if not result.passed and result.level == ValidationLevel.BLOCKING
        ]
        
        if blocking_failures:
            self.logger.error(f"Found {len(blocking_failures)} blocking validation failures")
            
        return blocking_failures
        
    def generate_validation_report(self, validation_results: List[ValidationResult]) -> str:
        """Generate formatted validation report"""
        
        passed_count = sum(1 for r in validation_results if r.passed)
        total_count = len(validation_results)
        
        report = f"""
🔍 ROMAN VALIDATION SYSTEM REPORT
{"=" * 50}

Summary: {passed_count}/{total_count} validations passed

"""
        
        # Group by validation level
        by_level = {}
        for result in validation_results:
            level = result.level.value
            if level not in by_level:
                by_level[level] = []
            by_level[level].append(result)
            
        for level, results in by_level.items():
            report += f"\n{level.upper()} VALIDATIONS:\n"
            
            for result in results:
                status = "✅ PASSED" if result.passed else "❌ FAILED"
                report += f"  {status}: {result.details.get('gate_name', 'Unknown')}\n"
                
                if not result.passed:
                    report += f"    Message: {result.message}\n"
                    if result.recovery_actions:
                        report += "    Recovery Actions:\n"
                        for action in result.recovery_actions:
                            report += f"      - {action}\n"
                    report += "\n"
                    
        return report


# Global validation system instance
_global_validation_system: Optional[RomanValidationSystem] = None

def get_validation_system() -> RomanValidationSystem:
    """Get global validation system instance"""
    global _global_validation_system
    
    if _global_validation_system is None:
        _global_validation_system = RomanValidationSystem()
        
    return _global_validation_system


def validate_roman_execution(command_name: str, context: Dict[str, Any] = None) -> bool:
    """
    Convenience function to validate Roman command execution
    
    Args:
        command_name: Name of command being executed
        context: Execution context
        
    Returns:
        bool: True if all blocking validations pass
    """
    
    validation_system = get_validation_system()
    results = validation_system.validate_pre_execution(command_name, context or {})
    
    blocking_failures = validation_system.check_blocking_failures(results)
    
    if blocking_failures:
        print("🚫 BLOCKING VALIDATION FAILURES DETECTED:")
        for failure in blocking_failures:
            print(f"   ❌ {failure.details.get('gate_name')}: {failure.message}")
            print("   📋 Recovery Actions:")
            for action in failure.recovery_actions:
                print(f"      - {action}")
            print()
        return False
        
    print("✅ All Roman validation gates passed - execution authorized")
    return True


# Testing function
def test_validation_system():
    """Test validation system functionality"""
    print("Testing Roman Validation System...")
    print("=" * 50)
    
    validation_system = get_validation_system()
    
    # Test pre-execution validation
    print("1. Testing pre-execution validation...")
    results = validation_system.validate_pre_execution("implement", {"test": True})
    
    passed_count = sum(1 for r in results if r.passed)
    print(f"   Validation results: {passed_count}/{len(results)} passed")
    
    # Test blocking failure detection
    print("\n2. Testing blocking failure detection...")
    blocking_failures = validation_system.check_blocking_failures(results)
    print(f"   Blocking failures found: {len(blocking_failures)}")
    
    # Test validation report
    print("\n3. Testing validation report generation...")
    report = validation_system.generate_validation_report(results)
    print("   Report generated successfully")
    
    # Test convenience function
    print("\n4. Testing convenience validation function...")
    is_valid = validate_roman_execution("test")
    print(f"   Validation result: {is_valid}")
    
    print("\nRoman Validation System test completed!")
    return validation_system


if __name__ == "__main__":
    test_validation = test_validation_system()