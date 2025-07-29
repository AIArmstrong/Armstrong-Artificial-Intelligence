"""
Unified Analysis Engine - Comprehensive Code & System Analysis
Merges: analyze_orchestrator, analyze_command_handler

Provides unified analysis capabilities with multi-agent coordination,
rate limiting, checkpointing, and comprehensive reporting.

Author: Hephaestus - Master of Functional Architecture
Version: 2.0 - Unified Analysis Layer
"""

import asyncio
import json
import time
import logging
from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from enum import Enum
from pathlib import Path
import aiofiles


class AnalysisFocus(Enum):
    """Analysis focus areas"""
    QUALITY = "quality"
    SECURITY = "security"
    PERFORMANCE = "performance"
    ARCHITECTURE = "architecture"
    INTEGRATION = "integration"
    COMPREHENSIVE = "comprehensive"


class AnalysisDepth(Enum):
    """Analysis depth levels"""
    QUICK = "quick"
    STANDARD = "standard"
    DEEP = "deep"


class AnalysisStatus(Enum):
    """Analysis task status"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    RETRYING = "retrying"


@dataclass
class AnalysisTask:
    """Represents a single analysis task for a specialized agent"""
    id: str
    agent_name: str
    focus_area: str
    command: str
    target_path: str
    status: AnalysisStatus = AnalysisStatus.PENDING
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    retry_count: int = 0
    execution_time: float = 0.0
    confidence_score: float = 0.0
    
    def __post_init__(self):
        if self.result is None:
            self.result = {}


@dataclass
class AnalysisSession:
    """Complete analysis session tracking"""
    session_id: str
    target_path: str
    focus: AnalysisFocus
    depth: AnalysisDepth
    tasks: List[AnalysisTask]
    start_time: float
    end_time: Optional[float] = None
    overall_success: bool = False
    synthesis: Optional[Dict[str, Any]] = None
    checkpoint_file: Optional[Path] = None


class RateLimiter:
    """Rate limiting with exponential backoff"""
    def __init__(self, initial_delay: float = 1.0, max_delay: float = 60.0, max_retries: int = 3):
        self.initial_delay = initial_delay
        self.max_delay = max_delay
        self.max_retries = max_retries
        self.last_call_time = 0
        self.consecutive_errors = 0
        
    async def wait_if_needed(self):
        """Wait if necessary to respect rate limits"""
        current_time = time.time()
        time_since_last = current_time - self.last_call_time
        
        if self.consecutive_errors > 0:
            delay = min(self.initial_delay * (2 ** self.consecutive_errors), self.max_delay)
            if time_since_last < delay:
                wait_time = delay - time_since_last
                await asyncio.sleep(wait_time)
        
        self.last_call_time = time.time()
    
    def record_success(self):
        """Record successful operation"""
        self.consecutive_errors = 0
        
    def record_error(self):
        """Record operation error"""
        self.consecutive_errors += 1
        
    def should_retry(self, retry_count: int) -> bool:
        """Check if retry should be attempted"""
        return retry_count < self.max_retries


class UnifiedAnalysisEngine:
    """
    Unified Analysis Engine - Comprehensive System Analysis
    
    Combines orchestration, command handling, agent coordination,
    and analysis execution into a cohesive analysis system.
    """
    
    def __init__(self):
        """Initialize unified analysis engine"""
        self.logger = self._setup_logging()
        self.rate_limiter = RateLimiter()
        self.batch_size = 2  # Process max 2 agents at a time
        
        # Analysis agents configuration
        self.analysis_agents = self._configure_analysis_agents()
        
        # Session management
        self.active_sessions: Dict[str, AnalysisSession] = {}
        self.session_history: List[AnalysisSession] = []
        
        # Performance metrics
        self.metrics = {
            "total_sessions": 0,
            "successful_sessions": 0,
            "total_tasks_executed": 0,
            "average_session_time": 0.0,
            "agent_success_rates": {}
        }
        
        self.logger.info("Unified Analysis Engine initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for analysis engine"""
        logger = logging.getLogger("unified_analysis_engine")
        logger.setLevel(logging.INFO)
        
        log_file = Path("C:/Users/Brandon/AAI/brain/logs/unified_analysis_engine.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _configure_analysis_agents(self) -> Dict[str, Dict[str, Any]]:
        """Configure analysis agents and their capabilities"""
        return {
            "code_quality_agent": {
                "name": "Code Quality Analyzer",
                "specialization": "Code quality assessment and maintainability analysis",
                "focus_areas": ["quality", "comprehensive"],
                "confidence_base": 0.85,
                "max_tokens": 2000,
                "analysis_patterns": ["large_files", "long_functions", "complexity", "maintainability"]
            },
            "security_agent": {
                "name": "Security Analyzer",
                "specialization": "Security vulnerability detection and threat assessment",
                "focus_areas": ["security", "comprehensive"],
                "confidence_base": 0.90,
                "max_tokens": 2000,
                "analysis_patterns": ["hardcoded_secrets", "sql_injection", "xss", "auth_issues"]
            },
            "performance_agent": {
                "name": "Performance Analyzer",
                "specialization": "Performance bottleneck identification and optimization",
                "focus_areas": ["performance", "comprehensive"],
                "confidence_base": 0.80,
                "max_tokens": 2000,
                "analysis_patterns": ["inefficient_algorithms", "nested_loops", "memory_leaks", "blocking_ops"]
            },
            "architecture_agent": {
                "name": "Architecture Analyzer",
                "specialization": "System architecture and design pattern analysis",
                "focus_areas": ["architecture", "comprehensive"],
                "confidence_base": 0.88,
                "max_tokens": 2000,
                "analysis_patterns": ["modularity", "coupling", "cohesion", "design_patterns"]
            },
            "integration_agent": {
                "name": "Integration Analyzer",
                "specialization": "Integration readiness and deployment analysis",
                "focus_areas": ["integration", "comprehensive"],
                "confidence_base": 0.75,
                "max_tokens": 1500,
                "analysis_patterns": ["test_coverage", "ci_cd", "dependencies", "deployment"]
            }
        }

    async def create_analysis_session(
        self,
        target_path: str,
        focus: AnalysisFocus = AnalysisFocus.COMPREHENSIVE,
        depth: AnalysisDepth = AnalysisDepth.STANDARD,
        session_id: Optional[str] = None
    ) -> AnalysisSession:
        """Create new analysis session with configured tasks"""
        
        if not session_id:
            session_id = f"analysis_{int(time.time())}"
            
        # Validate target path
        target = Path(target_path)
        if not target.exists():
            raise ValueError(f"Target path does not exist: {target_path}")
            
        # Create analysis tasks based on focus and depth
        tasks = self._create_analysis_tasks(target_path, focus, depth)
        
        # Setup checkpoint file
        checkpoint_file = Path(f"C:/Users/Brandon/AAI/brain/cache/analysis-{session_id}.json")
        
        session = AnalysisSession(
            session_id=session_id,
            target_path=target_path,
            focus=focus,
            depth=depth,
            tasks=tasks,
            start_time=time.time(),
            checkpoint_file=checkpoint_file
        )
        
        self.active_sessions[session_id] = session
        self.logger.info(f"Created analysis session: {session_id} with {len(tasks)} tasks")
        
        return session

    def _create_analysis_tasks(
        self, 
        target_path: str, 
        focus: AnalysisFocus, 
        depth: AnalysisDepth
    ) -> List[AnalysisTask]:
        """Create analysis tasks based on focus and depth"""
        
        tasks = []
        task_counter = 1
        
        # Select agents based on focus
        if focus == AnalysisFocus.COMPREHENSIVE:
            selected_agents = list(self.analysis_agents.keys())
        elif focus == AnalysisFocus.QUALITY:
            selected_agents = ["code_quality_agent", "architecture_agent"]
        elif focus == AnalysisFocus.SECURITY:
            selected_agents = ["security_agent", "code_quality_agent"]
        elif focus == AnalysisFocus.PERFORMANCE:
            selected_agents = ["performance_agent", "architecture_agent"]
        elif focus == AnalysisFocus.ARCHITECTURE:
            selected_agents = ["architecture_agent", "integration_agent"]
        elif focus == AnalysisFocus.INTEGRATION:
            selected_agents = ["integration_agent", "code_quality_agent"]
        else:
            selected_agents = ["code_quality_agent"]
            
        # Adjust for depth - limit agents for quick analysis
        if depth == AnalysisDepth.QUICK:
            selected_agents = selected_agents[:1]
        elif depth == AnalysisDepth.DEEP:
            # Deep analysis includes all relevant agents
            pass
            
        # Create tasks for selected agents
        for agent_key in selected_agents:
            agent_config = self.analysis_agents[agent_key]
            
            task = AnalysisTask(
                id=f"task_{task_counter:03d}",
                agent_name=agent_key,
                focus_area=agent_key.replace("_agent", ""),
                command=f"Analyze {target_path} for {agent_config['specialization']}",
                target_path=target_path
            )
            
            tasks.append(task)
            task_counter += 1
            
        return tasks

    async def execute_analysis_session(self, session_id: str) -> AnalysisSession:
        """Execute complete analysis session"""
        
        session = self.active_sessions.get(session_id)
        if not session:
            raise ValueError(f"Session not found: {session_id}")
            
        self.logger.info(f"Starting analysis session execution: {session_id}")
        
        try:
            # Process tasks in batches
            completed_tasks = []
            total_batches = (len(session.tasks) + self.batch_size - 1) // self.batch_size
            
            for i in range(0, len(session.tasks), self.batch_size):
                batch = session.tasks[i:i + self.batch_size]
                batch_num = i // self.batch_size + 1
                
                self.logger.info(f"Processing batch {batch_num}/{total_batches} - {len(batch)} tasks")
                
                batch_results = await self.execute_task_batch(batch)
                completed_tasks.extend(batch_results)
                
                # Save checkpoint after each batch
                await self.save_session_checkpoint(session)
                
                # Small delay between batches
                if i + self.batch_size < len(session.tasks):
                    await asyncio.sleep(2)
                    
            # Update session with completed tasks
            session.tasks = completed_tasks
            session.end_time = time.time()
            
            # Synthesize results
            session.synthesis = await self.synthesize_session_results(session)
            session.overall_success = self._evaluate_session_success(session)
            
            # Update metrics
            self._update_session_metrics(session)
            
            # Move to history
            self.session_history.append(session)
            del self.active_sessions[session_id]
            
            self.logger.info(f"Analysis session completed: {session_id}")
            
        except Exception as e:
            session.end_time = time.time()
            self.logger.error(f"Analysis session failed: {session_id} - {e}")
            raise
            
        return session

    async def execute_task_batch(self, tasks: List[AnalysisTask]) -> List[AnalysisTask]:
        """Execute batch of analysis tasks concurrently"""
        
        results = await asyncio.gather(
            *[self.execute_single_task(task) for task in tasks],
            return_exceptions=True
        )
        
        # Handle exceptions
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                tasks[i].status = AnalysisStatus.FAILED
                tasks[i].error = str(result)
                
        return tasks

    async def execute_single_task(self, task: AnalysisTask) -> AnalysisTask:
        """Execute single analysis task with retry logic"""
        
        while self.rate_limiter.should_retry(task.retry_count):
            try:
                await self.rate_limiter.wait_if_needed()
                
                task.status = AnalysisStatus.IN_PROGRESS
                start_time = time.time()
                
                # Execute analysis based on agent type
                if task.agent_name == "code_quality_agent":
                    task.result = await self.analyze_code_quality(task.target_path)
                elif task.agent_name == "security_agent":
                    task.result = await self.analyze_security(task.target_path)
                elif task.agent_name == "performance_agent":
                    task.result = await self.analyze_performance(task.target_path)
                elif task.agent_name == "architecture_agent":
                    task.result = await self.analyze_architecture(task.target_path)
                elif task.agent_name == "integration_agent":
                    task.result = await self.analyze_integration(task.target_path)
                else:
                    raise ValueError(f"Unknown agent: {task.agent_name}")
                
                task.execution_time = time.time() - start_time
                task.status = AnalysisStatus.COMPLETED
                task.confidence_score = task.result.get("confidence", 0.0)
                
                self.rate_limiter.record_success()
                return task
                
            except Exception as e:
                task.retry_count += 1
                task.error = str(e)
                self.rate_limiter.record_error()
                
                if not self.rate_limiter.should_retry(task.retry_count):
                    task.status = AnalysisStatus.FAILED
                    break
                else:
                    task.status = AnalysisStatus.RETRYING
                    
        return task

    async def analyze_code_quality(self, target_path: str) -> Dict[str, Any]:
        """Perform comprehensive code quality analysis"""
        findings = []
        issues_found = 0
        
        try:
            target = Path(target_path)
            code_files = []
            
            # Collect code files
            for ext in ["*.py", "*.js", "*.ts", "*.java", "*.cpp", "*.c"]:
                code_files.extend(target.rglob(ext))
            
            # Analyze each file (limit for performance)
            for file_path in code_files[:20]:
                try:
                    async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = await f.read()
                        
                    lines = content.split('\n')
                    
                    # Check file size
                    if len(lines) > 500:
                        findings.append({
                            "type": "large_file",
                            "file": str(file_path),
                            "severity": "medium",
                            "description": f"File is very large ({len(lines)} lines)",
                            "recommendation": "Consider breaking into smaller modules"
                        })
                        issues_found += 1
                        
                    # Check for long functions (simplified heuristic)
                    in_function = False
                    function_lines = 0
                    current_function = ""
                    
                    for line_num, line in enumerate(lines, 1):
                        stripped = line.strip()
                        if stripped.startswith('def ') or stripped.startswith('function '):
                            if in_function and function_lines > 50:
                                findings.append({
                                    "type": "long_function",
                                    "file": str(file_path),
                                    "line": line_num - function_lines,
                                    "severity": "medium",
                                    "description": f"Long function '{current_function}' ({function_lines} lines)",
                                    "recommendation": "Refactor into smaller functions"
                                })
                                issues_found += 1
                                
                            in_function = True
                            function_lines = 0
                            current_function = stripped.split('(')[0].replace('def ', '').replace('function ', '')
                        elif in_function and (not stripped or not line.startswith(' ')):
                            if function_lines > 50:
                                findings.append({
                                    "type": "long_function",
                                    "file": str(file_path),
                                    "line": line_num - function_lines,
                                    "severity": "medium",
                                    "description": f"Long function '{current_function}' ({function_lines} lines)",
                                    "recommendation": "Refactor into smaller functions"
                                })
                                issues_found += 1
                            in_function = False
                        elif in_function:
                            function_lines += 1
                            
                except Exception as e:
                    findings.append({
                        "type": "file_read_error",
                        "file": str(file_path),
                        "severity": "low",
                        "description": f"Error reading file: {str(e)}",
                        "recommendation": "Check file encoding and permissions"
                    })
                    
        except Exception as e:
            findings.append({
                "type": "analysis_error",
                "severity": "high",
                "description": f"Code quality analysis failed: {str(e)}",
                "recommendation": "Check target path and permissions"
            })
            
        # Calculate quality score
        quality_score = max(0.0, 1.0 - (issues_found * 0.05))
        
        return {
            "agent": "Code Quality Analyzer",
            "focus": "code_quality",
            "target": target_path,
            "findings": findings,
            "issues_found": issues_found,
            "quality_score": quality_score,
            "confidence": 0.85,
            "recommendations": [
                "Break down large files into smaller, focused modules",
                "Refactor long functions for better maintainability",
                "Add comprehensive documentation and type hints",
                "Consider automated code quality tools integration"
            ]
        }

    async def analyze_security(self, target_path: str) -> Dict[str, Any]:
        """Perform security vulnerability analysis"""
        findings = []
        issues_found = 0
        
        try:
            target = Path(target_path)
            
            # Security patterns to look for
            security_patterns = {
                "hardcoded_password": ["password", "pwd", "passwd"],
                "api_key": ["api_key", "apikey", "secret", "token"],
                "sql_injection": ["execute(", "query(", "SELECT", "INSERT", "UPDATE", "DELETE"],
                "file_inclusion": ["include", "require", "import"],
                "command_injection": ["os.system", "subprocess", "exec", "eval"]
            }
            
            # Analyze code files
            for file_path in target.rglob("*.py"):
                try:
                    async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = await f.read()
                        
                    content_lower = content.lower()
                    
                    for pattern_type, patterns in security_patterns.items():
                        for pattern in patterns:
                            if pattern in content_lower:
                                # More sophisticated detection would go here
                                findings.append({
                                    "type": pattern_type,
                                    "file": str(file_path),
                                    "severity": "high" if pattern_type in ["api_key", "hardcoded_password"] else "medium",
                                    "description": f"Potential {pattern_type.replace('_', ' ')} detected: '{pattern}'",
                                    "recommendation": f"Review and secure {pattern_type.replace('_', ' ')} usage"
                                })
                                issues_found += 1
                                break  # Only count once per file per pattern type
                                
                except Exception:
                    pass
                    
        except Exception as e:
            findings.append({
                "type": "security_analysis_error",
                "severity": "high",
                "description": f"Security analysis failed: {str(e)}",
                "recommendation": "Check target path and permissions"
            })
            
        # Calculate security score
        security_score = max(0.0, 1.0 - (issues_found * 0.1))
        
        return {
            "agent": "Security Analyzer",
            "focus": "security",
            "target": target_path,
            "findings": findings,
            "issues_found": issues_found,
            "security_score": security_score,
            "confidence": 0.90,
            "recommendations": [
                "Use environment variables for sensitive data",
                "Implement proper input validation and sanitization",
                "Regular security audits and dependency updates",
                "Follow OWASP security guidelines"
            ]
        }

    async def analyze_performance(self, target_path: str) -> Dict[str, Any]:
        """Perform performance analysis"""
        findings = []
        issues_found = 0
        
        try:
            target = Path(target_path)
            
            # Performance anti-patterns
            for file_path in target.rglob("*.py"):
                try:
                    async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = await f.read()
                        
                    # Check for performance issues
                    if "import *" in content:
                        findings.append({
                            "type": "wildcard_import",
                            "file": str(file_path),
                            "severity": "medium",
                            "description": "Wildcard imports can impact performance",
                            "recommendation": "Use specific imports instead"
                        })
                        issues_found += 1
                        
                    # Check for nested loops
                    loop_count = content.count("for ") + content.count("while ")
                    if loop_count > 3 and "range(" in content:
                        findings.append({
                            "type": "nested_loops",
                            "file": str(file_path),
                            "severity": "medium",
                            "description": f"Multiple loops detected ({loop_count}), potential performance impact",
                            "recommendation": "Consider algorithmic optimization"
                        })
                        issues_found += 1
                        
                except Exception:
                    pass
                    
        except Exception as e:
            findings.append({
                "type": "performance_analysis_error",
                "severity": "high",
                "description": f"Performance analysis failed: {str(e)}",
                "recommendation": "Check target path and permissions"
            })
            
        performance_score = max(0.0, 1.0 - (issues_found * 0.1))
        
        return {
            "agent": "Performance Analyzer",
            "focus": "performance",
            "target": target_path,
            "findings": findings,
            "issues_found": issues_found,
            "performance_score": performance_score,
            "confidence": 0.80,
            "recommendations": [
                "Profile code to identify actual bottlenecks",
                "Optimize database queries and add caching",
                "Use efficient data structures and algorithms",
                "Consider asynchronous processing where appropriate"
            ]
        }

    async def analyze_architecture(self, target_path: str) -> Dict[str, Any]:
        """Perform architecture analysis"""
        findings = []
        issues_found = 0
        
        try:
            target = Path(target_path)
            
            # Analyze project structure
            py_files = list(target.rglob("*.py"))
            js_files = list(target.rglob("*.js"))
            total_files = len(py_files) + len(js_files)
            
            # Check project size and organization
            if total_files > 100:
                findings.append({
                    "type": "large_codebase",
                    "severity": "medium",
                    "description": f"Large codebase detected ({total_files} files)",
                    "recommendation": "Consider modular architecture patterns"
                })
                issues_found += 1
                
            # Check for architectural patterns
            has_main = any("main" in str(f).lower() for f in py_files)
            has_init = any("__init__" in str(f) for f in py_files)
            has_config = any("config" in str(f).lower() for f in py_files)
            
            if not has_main and total_files > 5:
                findings.append({
                    "type": "no_entry_point",
                    "severity": "medium",
                    "description": "No clear entry point (main) detected",
                    "recommendation": "Define clear application entry points"
                })
                issues_found += 1
                
            if not has_init and total_files > 10:
                findings.append({
                    "type": "no_package_structure",
                    "severity": "low",
                    "description": "Limited package structure (__init__.py) detected",
                    "recommendation": "Implement proper Python package structure"
                })
                issues_found += 1
                
            if not has_config and total_files > 15:
                findings.append({
                    "type": "no_configuration",
                    "severity": "low",
                    "description": "No configuration management detected",
                    "recommendation": "Implement centralized configuration management"
                })
                issues_found += 1
                
        except Exception as e:
            findings.append({
                "type": "architecture_analysis_error",
                "severity": "high",
                "description": f"Architecture analysis failed: {str(e)}",
                "recommendation": "Check target path and permissions"
            })
            
        architecture_score = max(0.0, 1.0 - (issues_found * 0.15))
        
        return {
            "agent": "Architecture Analyzer",
            "focus": "architecture",
            "target": target_path,
            "findings": findings,
            "issues_found": issues_found,
            "architecture_score": architecture_score,
            "confidence": 0.88,
            "recommendations": [
                "Implement clear separation of concerns",
                "Follow established design patterns",
                "Create proper module and package structure",
                "Document architectural decisions"
            ]
        }

    async def analyze_integration(self, target_path: str) -> Dict[str, Any]:
        """Perform integration and deployment readiness analysis"""
        findings = []
        issues_found = 0
        
        try:
            target = Path(target_path)
            
            # Check for test files
            test_files = list(target.rglob("*test*.py")) + list(target.rglob("test_*.py"))
            if not test_files:
                findings.append({
                    "type": "no_tests",
                    "severity": "high",
                    "description": "No test files detected",
                    "recommendation": "Implement comprehensive test suite"
                })
                issues_found += 1
                
            # Check for dependency management
            req_files = list(target.rglob("requirements*.txt"))
            package_files = list(target.rglob("package.json"))
            pyproject_files = list(target.rglob("pyproject.toml"))
            
            if not (req_files or package_files or pyproject_files):
                findings.append({
                    "type": "no_dependency_management",
                    "severity": "medium",
                    "description": "No dependency management files detected",
                    "recommendation": "Add requirements.txt or pyproject.toml"
                })
                issues_found += 1
                
            # Check for CI/CD configuration
            ci_files = list(target.rglob(".github/workflows/*.yml")) + list(target.rglob(".gitlab-ci.yml"))
            if not ci_files:
                findings.append({
                    "type": "no_ci_cd",
                    "severity": "medium",
                    "description": "No CI/CD configuration detected",
                    "recommendation": "Implement CI/CD pipeline"
                })
                issues_found += 1
                
            # Check for documentation
            doc_files = list(target.rglob("README*")) + list(target.rglob("*.md"))
            if len(doc_files) < 2:
                findings.append({
                    "type": "limited_documentation",
                    "severity": "low",
                    "description": "Limited documentation detected",
                    "recommendation": "Add comprehensive documentation"
                })
                issues_found += 1
                
        except Exception as e:
            findings.append({
                "type": "integration_analysis_error",
                "severity": "high",
                "description": f"Integration analysis failed: {str(e)}",
                "recommendation": "Check target path and permissions"
            })
            
        integration_score = max(0.0, 1.0 - (issues_found * 0.2))
        
        return {
            "agent": "Integration Analyzer",
            "focus": "integration",
            "target": target_path,
            "findings": findings,
            "issues_found": issues_found,
            "integration_score": integration_score,
            "confidence": 0.75,
            "recommendations": [
                "Implement comprehensive test coverage",
                "Set up CI/CD pipeline for automated testing",
                "Document deployment procedures",
                "Establish monitoring and logging"
            ]
        }

    async def synthesize_session_results(self, session: AnalysisSession) -> Dict[str, Any]:
        """Synthesize results from all analysis tasks in session"""
        
        successful_tasks = [t for t in session.tasks if t.status == AnalysisStatus.COMPLETED]
        failed_tasks = [t for t in session.tasks if t.status == AnalysisStatus.FAILED]
        
        synthesis = {
            "session_id": session.session_id,
            "target": session.target_path,
            "focus": session.focus.value,
            "depth": session.depth.value,
            "timestamp": time.time(),
            "execution_time": (session.end_time or time.time()) - session.start_time,
            "summary": {
                "total_tasks": len(session.tasks),
                "successful_tasks": len(successful_tasks),
                "failed_tasks": len(failed_tasks),
                "overall_success_rate": len(successful_tasks) / len(session.tasks) if session.tasks else 0
            },
            "findings_by_focus": {},
            "overall_scores": {},
            "priority_issues": [],
            "recommendations": [],
            "errors": []
        }
        
        # Aggregate findings by focus area
        for task in successful_tasks:
            if task.result:
                synthesis["findings_by_focus"][task.focus_area] = task.result
                
                # Extract overall scores
                for key in task.result:
                    if key.endswith("_score"):
                        synthesis["overall_scores"][key] = task.result[key]
                        
                # Collect high-priority issues
                if "findings" in task.result:
                    for finding in task.result["findings"]:
                        if isinstance(finding, dict) and finding.get("severity") == "high":
                            synthesis["priority_issues"].append({
                                "focus_area": task.focus_area,
                                "finding": finding
                            })
                
        # Collect errors from failed tasks
        for task in failed_tasks:
            synthesis["errors"].append({
                "task_id": task.id,
                "agent": task.agent_name,
                "error": task.error,
                "retry_count": task.retry_count
            })
            
        # Generate consolidated recommendations
        synthesis["recommendations"] = self._generate_consolidated_recommendations(synthesis)
        
        return synthesis

    def _generate_consolidated_recommendations(self, synthesis: Dict[str, Any]) -> List[str]:
        """Generate consolidated recommendations from all findings"""
        recommendations = []
        
        # Priority-based recommendations
        if synthesis["priority_issues"]:
            recommendations.append(f"Address {len(synthesis['priority_issues'])} high-priority security/quality issues immediately")
            
        # Score-based recommendations
        scores = synthesis["overall_scores"]
        if scores:
            avg_score = sum(scores.values()) / len(scores)
            if avg_score < 0.7:
                recommendations.append("Overall system health is below acceptable threshold - comprehensive improvements needed")
            elif avg_score < 0.8:
                recommendations.append("System health is adequate but has room for improvement")
            else:
                recommendations.append("System health is good - maintain current quality standards")
                
        # Focus-specific recommendations
        findings = synthesis["findings_by_focus"]
        if "security" in findings and findings["security"]["issues_found"] > 0:
            recommendations.append("Implement security hardening measures as priority")
        if "performance" in findings and findings["performance"]["issues_found"] > 3:
            recommendations.append("Performance optimization should be next development focus")
        if "integration" in findings and findings["integration"]["issues_found"] > 2:
            recommendations.append("Improve CI/CD and deployment readiness")
            
        return recommendations[:5]  # Limit to top 5 recommendations

    def _evaluate_session_success(self, session: AnalysisSession) -> bool:
        """Evaluate if session was successful"""
        if not session.tasks:
            return False
            
        successful_count = sum(1 for t in session.tasks if t.status == AnalysisStatus.COMPLETED)
        success_rate = successful_count / len(session.tasks)
        
        return success_rate >= 0.7  # 70% success rate threshold

    def _update_session_metrics(self, session: AnalysisSession):
        """Update performance metrics based on session results"""
        self.metrics["total_sessions"] += 1
        
        if session.overall_success:
            self.metrics["successful_sessions"] += 1
            
        self.metrics["total_tasks_executed"] += len(session.tasks)
        
        # Update average session time
        session_time = (session.end_time or time.time()) - session.start_time
        total_sessions = self.metrics["total_sessions"]
        current_avg = self.metrics["average_session_time"]
        self.metrics["average_session_time"] = (current_avg * (total_sessions - 1) + session_time) / total_sessions
        
        # Update agent success rates
        for task in session.tasks:
            agent_name = task.agent_name
            if agent_name not in self.metrics["agent_success_rates"]:
                self.metrics["agent_success_rates"][agent_name] = {"total": 0, "successful": 0}
                
            self.metrics["agent_success_rates"][agent_name]["total"] += 1
            if task.status == AnalysisStatus.COMPLETED:
                self.metrics["agent_success_rates"][agent_name]["successful"] += 1

    async def save_session_checkpoint(self, session: AnalysisSession):
        """Save session checkpoint for recovery"""
        if not session.checkpoint_file:
            return
            
        checkpoint_data = {
            "session_id": session.session_id,
            "target_path": session.target_path,
            "focus": session.focus.value,
            "depth": session.depth.value,
            "start_time": session.start_time,
            "tasks": [
                {
                    "id": task.id,
                    "agent_name": task.agent_name,
                    "focus_area": task.focus_area,
                    "status": task.status.value,
                    "result": task.result,
                    "error": task.error,
                    "retry_count": task.retry_count,
                    "execution_time": task.execution_time,
                    "confidence_score": task.confidence_score
                }
                for task in session.tasks
            ]
        }
        
        session.checkpoint_file.parent.mkdir(parents=True, exist_ok=True)
        async with aiofiles.open(session.checkpoint_file, 'w') as f:
            await f.write(json.dumps(checkpoint_data, indent=2))

    async def load_session_checkpoint(self, checkpoint_file: Path) -> Optional[AnalysisSession]:
        """Load session from checkpoint file"""
        if not checkpoint_file.exists():
            return None
            
        try:
            async with aiofiles.open(checkpoint_file, 'r') as f:
                data = json.loads(await f.read())
                
            # Reconstruct session
            tasks = []
            for task_data in data.get('tasks', []):
                task = AnalysisTask(
                    id=task_data['id'],
                    agent_name=task_data['agent_name'],
                    focus_area=task_data['focus_area'],
                    command=f"Analyze {data['target_path']} for {task_data['focus_area']}",
                    target_path=data['target_path'],
                    status=AnalysisStatus(task_data['status']),
                    result=task_data.get('result'),
                    error=task_data.get('error'),
                    retry_count=task_data.get('retry_count', 0),
                    execution_time=task_data.get('execution_time', 0.0),
                    confidence_score=task_data.get('confidence_score', 0.0)
                )
                tasks.append(task)
                
            session = AnalysisSession(
                session_id=data['session_id'],
                target_path=data['target_path'],
                focus=AnalysisFocus(data['focus']),
                depth=AnalysisDepth(data['depth']),
                tasks=tasks,
                start_time=data['start_time'],
                checkpoint_file=checkpoint_file
            )
            
            return session
            
        except Exception as e:
            self.logger.error(f"Error loading checkpoint: {e}")
            return None

    def get_session_status(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get status of analysis session"""
        session = self.active_sessions.get(session_id)
        if not session:
            # Check history
            for hist_session in self.session_history:
                if hist_session.session_id == session_id:
                    session = hist_session
                    break
                    
        if not session:
            return None
            
        return {
            "session_id": session.session_id,
            "target": session.target_path,
            "focus": session.focus.value,
            "depth": session.depth.value,
            "status": "active" if session_id in self.active_sessions else "completed",
            "overall_success": session.overall_success,
            "total_tasks": len(session.tasks),
            "completed_tasks": sum(1 for t in session.tasks if t.status == AnalysisStatus.COMPLETED),
            "failed_tasks": sum(1 for t in session.tasks if t.status == AnalysisStatus.FAILED),
            "execution_time": (session.end_time or time.time()) - session.start_time,
            "synthesis_available": bool(session.synthesis)
        }

    def get_engine_metrics(self) -> Dict[str, Any]:
        """Get analysis engine performance metrics"""
        return {
            "metrics": self.metrics,
            "active_sessions": len(self.active_sessions),
            "session_history_count": len(self.session_history),
            "analysis_agents": len(self.analysis_agents),
            "rate_limiter_status": {
                "consecutive_errors": self.rate_limiter.consecutive_errors,
                "max_retries": self.rate_limiter.max_retries
            }
        }


# Global engine instance
_global_engine: Optional[UnifiedAnalysisEngine] = None

def get_analysis_engine() -> UnifiedAnalysisEngine:
    """Get global analysis engine instance"""
    global _global_engine
    
    if _global_engine is None:
        _global_engine = UnifiedAnalysisEngine()
        
    return _global_engine


async def analyze_target(
    target_path: str,
    focus: str = "comprehensive",
    depth: str = "standard"
) -> Dict[str, Any]:
    """
    Convenience function for performing analysis
    
    Usage in XML instructions:
    result = await analyze_target("/path/to/code", "security", "deep")
    """
    engine = get_analysis_engine()
    
    # Create and execute session
    session = await engine.create_analysis_session(
        target_path,
        AnalysisFocus(focus.lower()),
        AnalysisDepth(depth.lower())
    )
    
    completed_session = await engine.execute_analysis_session(session.session_id)
    return completed_session.synthesis or {}


# Testing function
async def test_analysis_engine():
    """Test unified analysis engine functionality"""
    print("Testing Unified Analysis Engine...")
    print("=" * 50)
    
    engine = get_analysis_engine()
    
    # Test engine metrics
    print("1. Engine Metrics:")
    metrics = engine.get_engine_metrics()
    print(f"   Analysis agents: {metrics['analysis_agents']}")
    print(f"   Active sessions: {metrics['active_sessions']}")
    
    # Test analysis session
    print("\n2. Analysis Session:")
    try:
        session = await engine.create_analysis_session(
            "C:/Users/Brandon/AAI/AI-Intelligence/brain/modules",
            AnalysisFocus.QUALITY,
            AnalysisDepth.QUICK
        )
        
        print(f"   Session ID: {session.session_id}")
        print(f"   Tasks created: {len(session.tasks)}")
        
        # Execute session
        completed_session = await engine.execute_analysis_session(session.session_id)
        
        print(f"   Session completed: {completed_session.overall_success}")
        print(f"   Execution time: {completed_session.end_time - completed_session.start_time:.2f}s")
        
        if completed_session.synthesis:
            print(f"   Issues found: {len(completed_session.synthesis.get('priority_issues', []))}")
            print(f"   Recommendations: {len(completed_session.synthesis.get('recommendations', []))}")
            
    except Exception as e:
        print(f"   Analysis failed: {e}")
    
    print("\nUnified Analysis Engine test completed!")
    return engine


if __name__ == "__main__":
    asyncio.run(test_analysis_engine())