"""
File Path Validation Agent

This agent performs comprehensive validation of file path case sensitivity fixes
in the Roman Command System, specifically focusing on the Claude.md vs CLAUDE.md
issues and ensuring all file references are correctly cased.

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
import re

class FilePathValidationAgent:
    """
    Specialized agent for validating file path case sensitivity fixes
    """
    
    def __init__(self):
        self.validation_results = {
            "agent_name": "File Path Validation Agent",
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
        logger = logging.getLogger("file_path_validation_agent")
        logger.setLevel(logging.INFO)
        
        # Create file handler for validation logs
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/file_path_validation.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        handler = logging.FileHandler(log_file)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        return logger
        
    def execute_validation(self) -> Dict[str, Any]:
        """Execute comprehensive file path validation"""
        self.logger.info("Starting File Path validation")
        
        try:
            # Test 1: CLAUDE.md File Existence and Accessibility
            self._test_claude_md_file()
            
            # Test 2: Roman Execution Controller File Path References
            self._test_roman_controller_file_paths()
            
            # Test 3: Instruction File Path References
            self._test_instruction_file_paths()
            
            # Test 4: Standards Directory File Paths
            self._test_standards_file_paths()
            
            # Test 5: Module Import Path Consistency
            self._test_module_import_paths()
            
            # Test 6: Dashboard File Path References
            self._test_dashboard_file_paths()
            
            # Test 7: Case Sensitivity Validation Across System
            self._test_case_sensitivity_consistency()
            
            # Generate final assessment
            self._generate_final_assessment()
            
        except Exception as e:
            self.logger.error(f"Validation execution failed: {e}")
            self.validation_results["blocking_issues"].append({
                "category": "validation_framework_error",
                "message": f"File path validation agent execution failed: {str(e)}",
                "traceback": traceback.format_exc()
            })
            
        return self.validation_results
        
    def _test_claude_md_file(self):
        """Test CLAUDE.md file existence and accessibility"""
        test_name = "CLAUDE.md File Validation"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            # Check for correct CLAUDE.md (uppercase)
            correct_path = Path("/mnt/c/Users/Brandon/AAI/brain/CLAUDE.md")
            incorrect_path = Path("/mnt/c/Users/Brandon/AAI/brain/Claude.md")
            
            if correct_path.exists():
                self._add_success_metric(test_name, "CLAUDE.md exists with correct case", True)
                
                # Check file accessibility
                try:
                    with open(correct_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if len(content) > 100:  # Basic content check
                            self._add_success_metric(test_name, "CLAUDE.md readable with content", True)
                        else:
                            self._add_critical_finding(
                                test_name,
                                "ISSUE: CLAUDE.md exists but appears empty or minimal",
                                "File may not contain required intelligence data"
                            )
                except Exception as e:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: CLAUDE.md exists but not readable: {str(e)}",
                        "File access permissions or encoding issue"
                    )
            else:
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: CLAUDE.md not found at correct path",
                    "Core intelligence file missing - system cannot function"
                )
                
            # Check that incorrect case doesn't exist (cleanup verification)
            if incorrect_path.exists():
                self._add_critical_finding(
                    test_name,
                    "ISSUE: Claude.md (lowercase) still exists",
                    "Old file not cleaned up - may cause confusion"
                )
            else:
                self._add_success_metric(test_name, "Old Claude.md properly cleaned up", True)
                
            # Check for any other case variations
            brain_dir = Path("/mnt/c/Users/Brandon/AAI/brain")
            claude_variations = []
            
            for file in brain_dir.glob("*laude*"):
                if file.name.lower().startswith('claude') and file.name.endswith('.md'):
                    claude_variations.append(file.name)
                    
            if len(claude_variations) == 1 and claude_variations[0] == "CLAUDE.md":
                self._add_success_metric(test_name, "Only correct CLAUDE.md variant exists", True)
            else:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Multiple Claude file variants found: {claude_variations}",
                    "File naming inconsistency may cause system issues"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: CLAUDE.md test failed: {str(e)}",
                "Cannot validate core intelligence file"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_roman_controller_file_paths(self):
        """Test file path references in Roman execution controller"""
        test_name = "Roman Controller File Path References"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            controller_path = Path("/mnt/c/Users/Brandon/AAI/brain/modules/roman_execution_controller.py")
            
            if not controller_path.exists():
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: roman_execution_controller.py not found",
                    "Cannot validate file path references"
                )
                return
                
            # Read controller file content
            with open(controller_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Check for CLAUDE.md references (should be uppercase)
            claude_refs = re.findall(r'["\'][^"\']*[Cc]laude\.md[^"\']*["\']', content)
            
            incorrect_claude_refs = []
            correct_claude_refs = []
            
            for ref in claude_refs:
                if "CLAUDE.md" in ref:
                    correct_claude_refs.append(ref)
                elif "Claude.md" in ref or "claude.md" in ref:
                    incorrect_claude_refs.append(ref)
                    
            if incorrect_claude_refs:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Found incorrect Claude.md references: {incorrect_claude_refs}",
                    "Case sensitivity fix not properly applied in controller"
                )
            else:
                self._add_success_metric(test_name, "No incorrect Claude.md references", True)
                
            if correct_claude_refs:
                self._add_success_metric(test_name, f"Correct CLAUDE.md references found: {len(correct_claude_refs)}", True)
            else:
                self._add_critical_finding(
                    test_name,
                    "ISSUE: No CLAUDE.md references found in controller",
                    "Controller may not be referencing intelligence file correctly"
                )
                
            # Check specific line that was causing issues
            claude_path_line = '/mnt/c/Users/Brandon/AAI/brain/CLAUDE.md'
            if claude_path_line in content:
                self._add_success_metric(test_name, "Correct CLAUDE.md path hardcoded properly", True)
            else:
                # Check for any variations
                brain_claude_refs = re.findall(r'/mnt/c/Users/Brandon/AAI/brain/[Cc]laude\.md', content)
                if brain_claude_refs:
                    incorrect_refs = [ref for ref in brain_claude_refs if "CLAUDE.md" not in ref]
                    if incorrect_refs:
                        self._add_critical_finding(
                            test_name,
                            f"CRITICAL: Found hardcoded incorrect paths: {incorrect_refs}",
                            "Path case sensitivity not fixed in hardcoded references"
                        )
                else:
                    self.logger.info("No hardcoded brain/Claude.md paths found")
                    
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Controller file path test failed: {str(e)}",
                "Cannot validate controller file path references"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_instruction_file_paths(self):
        """Test file path references in instruction files"""
        test_name = "Instruction File Path References"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            instruction_files = [
                "/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md",
                "/mnt/c/Users/Brandon/AAI/brain/instructions/analyze.md",
                "/mnt/c/Users/Brandon/AAI/brain/instructions/test.md",
                "/mnt/c/Users/Brandon/AAI/brain/instructions/generate-prp.md"
            ]
            
            total_files_checked = 0
            files_with_issues = 0
            
            for instruction_file in instruction_files:
                file_path = Path(instruction_file)
                
                if not file_path.exists():
                    continue
                    
                total_files_checked += 1
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # Check for Claude.md references (should be CLAUDE.md)
                claude_refs = re.findall(r'[Cc]laude\.md', content)
                incorrect_refs = [ref for ref in claude_refs if ref != "CLAUDE.md"]
                
                if incorrect_refs:
                    files_with_issues += 1
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: {file_path.name} contains incorrect Claude references: {incorrect_refs}",
                        "Instruction file not updated with correct case"
                    )
                    
                # Check for standards path references
                standards_refs = re.findall(r'brain/standards/[\w-]+\.md', content)
                
                if standards_refs:
                    self._add_success_metric(test_name, f"{file_path.name} has standards references", True)
                    
            if total_files_checked > 0:
                if files_with_issues == 0:
                    self._add_success_metric(test_name, f"All {total_files_checked} instruction files clean", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: {files_with_issues}/{total_files_checked} instruction files have path issues",
                        "Some instruction files not properly updated"
                    )
            else:
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: No instruction files found to validate",
                    "Instruction file system may be broken"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Instruction file path test failed: {str(e)}",
                "Cannot validate instruction file paths"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_standards_file_paths(self):
        """Test standards directory file path consistency"""
        test_name = "Standards File Path Validation"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            standards_dir = Path("/mnt/c/Users/Brandon/AAI/brain/standards")
            
            if not standards_dir.exists():
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: Standards directory not found",
                    "Standards loading system cannot function"
                )
                return
                
            # Check required standards files
            required_files = [
                "command-protocols.md",
                "validation-gates.md",
                "intelligence-defaults.md", 
                "error-templates.md",
                "execution-control.md"
            ]
            
            missing_files = []
            existing_files = []
            
            for required_file in required_files:
                file_path = standards_dir / required_file
                if file_path.exists():
                    existing_files.append(required_file)
                else:
                    missing_files.append(required_file)
                    
            if missing_files:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Missing required standards files: {missing_files}",
                    "Standards system incomplete - validation will fail"
                )
            else:
                self._add_success_metric(test_name, "All required standards files present", True)
                
            if existing_files:
                self._add_success_metric(test_name, f"Standards files found: {len(existing_files)}", True)
                
            # Check for case sensitivity issues in standards references
            for file_name in existing_files:
                file_path = standards_dir / file_name
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    # Check for any Claude.md references in standards files
                    claude_refs = re.findall(r'[Cc]laude\.md', content)
                    incorrect_refs = [ref for ref in claude_refs if ref != "CLAUDE.md"]
                    
                    if incorrect_refs:
                        self._add_critical_finding(
                            test_name,
                            f"ISSUE: {file_name} contains incorrect Claude references: {incorrect_refs}",
                            "Standards file not updated with correct case"
                        )
                        
                except Exception as e:
                    self.logger.warning(f"Could not read standards file {file_name}: {e}")
                    
            # Check directory case sensitivity
            if standards_dir.name == "standards":  # Should be lowercase
                self._add_success_metric(test_name, "Standards directory case correct", True)
            else:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Standards directory case incorrect: {standards_dir.name}",
                    "Directory naming inconsistency"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Standards file path test failed: {str(e)}",
                "Cannot validate standards file paths"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_module_import_paths(self):
        """Test module import path consistency and availability"""
        test_name = "Module Import Path Validation"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            modules_dir = Path("/mnt/c/Users/Brandon/AAI/brain/modules")
            
            if not modules_dir.exists():
                self._add_critical_finding(
                    test_name,
                    "CRITICAL: Modules directory not found",
                    "Roman system modules unavailable"
                )
                return
                
            # Check key Roman system modules
            required_modules = [
                "roman_execution_controller.py",
                "roman_command_launcher.py",
                "roman_openrouter_bridge.py",
                "roman_agent_mapper.py",
                "roman_tool_executor.py"
            ]
            
            missing_modules = []
            existing_modules = []
            
            for module in required_modules:
                module_path = modules_dir / module
                if module_path.exists():
                    existing_modules.append(module)
                else:
                    missing_modules.append(module)
                    
            if missing_modules:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Missing required modules: {missing_modules}",
                    "Roman system functionality incomplete"
                )
            else:
                self._add_success_metric(test_name, "All required Roman modules present", True)
                
            # Test actual import capability
            import sys
            sys.path.append(str(modules_dir))
            
            import_successes = 0
            import_failures = []
            
            for module in existing_modules:
                module_name = module.replace('.py', '')
                try:
                    __import__(module_name)
                    import_successes += 1
                except ImportError as e:
                    import_failures.append(f"{module}: {str(e)}")
                    
            if import_failures:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Import failures: {import_failures}",
                    "Modules exist but have import issues"
                )
            else:
                self._add_success_metric(test_name, f"All {import_successes} modules importable", True)
                
            # Check for file naming consistency (should be lowercase with underscores)
            inconsistent_names = []
            for module_file in modules_dir.glob("*.py"):
                if not module_file.name.islower() or '-' in module_file.name:
                    inconsistent_names.append(module_file.name)
                    
            if inconsistent_names:
                self._add_critical_finding(
                    test_name,
                    f"ISSUE: Inconsistent module naming: {inconsistent_names}",
                    "Module naming not following Python conventions"
                )
            else:
                self._add_success_metric(test_name, "Module naming conventions followed", True)
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Module import test failed: {str(e)}",
                "Cannot validate module import paths"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_dashboard_file_paths(self):
        """Test dashboard file path references and accessibility"""
        test_name = "Dashboard File Path Validation"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            dashboard_dir = Path("/mnt/c/Users/Brandon/AAI/dashboards")
            
            # Check if dashboard directory exists
            if not dashboard_dir.exists():
                self._add_critical_finding(
                    test_name,
                    "ISSUE: Dashboard directory not found",
                    "Dashboard functionality unavailable - may cause validation failures"
                )
                return
                
            # Check for status.md file (required by Roman system)
            status_file = dashboard_dir / "status.md"
            
            if status_file.exists():
                self._add_success_metric(test_name, "Dashboard status.md exists", True)
                
                # Check file age (Roman system requires < 5 minutes for some validations)
                file_age = time.time() - status_file.stat().st_mtime
                
                if file_age < 300:  # 5 minutes
                    self._add_success_metric(test_name, "Dashboard status.md is current", True)
                else:
                    self.logger.info(f"Dashboard file age: {file_age:.0f} seconds (older than 5 minutes)")
                    
                # Check readability
                try:
                    with open(status_file, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if len(content) > 10:
                            self._add_success_metric(test_name, "Dashboard status.md readable", True)
                        else:
                            self._add_critical_finding(
                                test_name,
                                "ISSUE: Dashboard status.md exists but appears empty",
                                "Dashboard content may be invalid"
                            )
                except Exception as e:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: Dashboard status.md not readable: {str(e)}",
                        "Dashboard file access issue"
                    )
            else:
                self.logger.info("Dashboard status.md not found (may be created on demand)")
                
            # Check dashboard path references in Roman controller
            controller_path = Path("/mnt/c/Users/Brandon/AAI/brain/modules/roman_execution_controller.py")
            
            if controller_path.exists():
                with open(controller_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                # Look for dashboard path references
                dashboard_refs = re.findall(r'/mnt/c/Users/Brandon/AAI/dashboards/[\w.-]+', content)
                
                if dashboard_refs:
                    self._add_success_metric(test_name, f"Dashboard paths referenced in controller: {len(dashboard_refs)}", True)
                    
                    # Check that all referenced paths use correct case
                    incorrect_dashboard_refs = [ref for ref in dashboard_refs if "/Dashboards/" in ref or "/DASHBOARDS/" in ref]
                    
                    if incorrect_dashboard_refs:
                        self._add_critical_finding(
                            test_name,
                            f"ISSUE: Incorrect dashboard path case: {incorrect_dashboard_refs}",
                            "Dashboard path case sensitivity issue"
                        )
                    else:
                        self._add_success_metric(test_name, "Dashboard path case correct in controller", True)
                        
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Dashboard file path test failed: {str(e)}",
                "Cannot validate dashboard file paths"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _test_case_sensitivity_consistency(self):
        """Test overall case sensitivity consistency across the system"""
        test_name = "Case Sensitivity Consistency"
        self.logger.info(f"Testing: {test_name}")
        
        try:
            # Define expected case patterns
            expected_patterns = {
                "CLAUDE.md": "Should be uppercase",
                "brain/": "Should be lowercase", 
                "modules/": "Should be lowercase",
                "standards/": "Should be lowercase",
                "instructions/": "Should be lowercase",
                "dashboards/": "Should be lowercase"
            }
            
            # Check actual file system structure
            base_path = Path("/mnt/c/Users/Brandon/AAI")
            
            # Check brain directory case
            brain_dir = base_path / "brain"
            if brain_dir.exists():
                if brain_dir.name == "brain":
                    self._add_success_metric(test_name, "Brain directory case correct", True)
                else:
                    self._add_critical_finding(
                        test_name,
                        f"ISSUE: Brain directory case incorrect: {brain_dir.name}",
                        "Root directory case inconsistency"
                    )
                    
                # Check subdirectories
                subdirs = ["modules", "standards", "instructions"]
                for subdir in subdirs:
                    subdir_path = brain_dir / subdir
                    if subdir_path.exists():
                        if subdir_path.name == subdir:
                            self._add_success_metric(test_name, f"{subdir} directory case correct", True)
                        else:
                            self._add_critical_finding(
                                test_name,
                                f"ISSUE: {subdir} directory case incorrect: {subdir_path.name}",
                                "Subdirectory case inconsistency"
                            )
                            
            # Check for common case sensitivity problems in code
            problematic_patterns = [
                (r'["\'][^"\']*[Cc]laude\.md[^"\']*["\']', "Claude.md case variations"),
                (r'/Brain/', "Brain directory with wrong case"),
                (r'/Modules/', "Modules directory with wrong case"),
                (r'/Standards/', "Standards directory with wrong case")
            ]
            
            # Scan key files for problematic patterns
            files_to_scan = [
                "/mnt/c/Users/Brandon/AAI/brain/modules/roman_execution_controller.py",
                "/mnt/c/Users/Brandon/AAI/brain/instructions/implement.md",
                "/mnt/c/Users/Brandon/AAI/.claude/commands/implement.md"
            ]
            
            total_issues = 0
            
            for file_path in files_to_scan:
                path = Path(file_path)
                if not path.exists():
                    continue
                    
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    for pattern, description in problematic_patterns:
                        matches = re.findall(pattern, content)
                        if matches:
                            total_issues += len(matches)
                            self._add_critical_finding(
                                test_name,
                                f"ISSUE: {path.name} contains {description}: {matches}",
                                "Case sensitivity not consistently applied"
                            )
                            
                except Exception as e:
                    self.logger.warning(f"Could not scan {path}: {e}")
                    
            if total_issues == 0:
                self._add_success_metric(test_name, "No case sensitivity issues found", True)
            else:
                self._add_critical_finding(
                    test_name,
                    f"CRITICAL: Found {total_issues} case sensitivity issues",
                    "System-wide case sensitivity not properly fixed"
                )
                
        except Exception as e:
            self._add_critical_finding(
                test_name,
                f"ERROR: Case sensitivity test failed: {str(e)}",
                "Cannot validate case sensitivity consistency"
            )
            
        self.validation_results["tests_executed"].append(test_name)
        
    def _generate_final_assessment(self):
        """Generate final assessment of file path validation"""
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
                "Fix all file path case sensitivity issues immediately",
                "Ensure CLAUDE.md is consistently referenced with uppercase",
                "Update all hardcoded paths to use correct case",
                "Implement automated case sensitivity checking"
            ])
        else:
            self.validation_results["recommendations"].extend([
                "File path case sensitivity appears properly fixed",
                "Monitor for future case sensitivity regressions",
                "Consider implementing case sensitivity linting"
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
        
        self.logger.info(f"File path validation complete: {overall_status} ({success_rate:.1f}% success rate)")
        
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
        report.append("FILE PATH VALIDATION AGENT REPORT")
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
def test_file_path_validation():
    """Test the File Path Validation Agent"""
    agent = FilePathValidationAgent()
    results = agent.execute_validation()
    
    print(agent.get_validation_report())
    
    return results


if __name__ == "__main__":
    test_results = test_file_path_validation()
    print(f"\nValidation completed: {test_results['final_assessment']['overall_status']}")