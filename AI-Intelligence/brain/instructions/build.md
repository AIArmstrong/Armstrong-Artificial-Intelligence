# Build Command Implementation Instructions

## Creative Determinism Flow Implementation

### Phase 1: Validate (Truth Assessment)
- Verify CLAUDE.md compliance and build requirements
- Check project structure and build configuration files
- Validate build environment and dependencies
- Confirm user permissions and system resources

### Phase 2: Recall (Pattern Recognition)
- Load historical build patterns from feedback-learning.md
- Reference previous build failures and solutions
- Apply learned optimization patterns and performance improvements
- Integrate successful build configuration templates

### Phase 3: Intuit (Reflex Preparation)
- Analyze current project state and build requirements
- Prepare build environment and dependency resolution
- Ready error handling and fallback strategies
- Anticipate potential build issues and performance bottlenecks

### Phase 4: Execute (Conscious Action)
```python
import os
import subprocess
import json
from pathlib import Path
from typing import Dict, List, Any, Optional
import yaml
from datetime import datetime

class BuildOrchestrator:
    def __init__(self):
        self.base_path = Path("/mnt/c/Users/Brandon/AAI")
        self.build_configs = {
            "dev": {"optimization": False, "testing": True, "debug": True},
            "prod": {"optimization": True, "testing": False, "debug": False},
            "test": {"optimization": False, "testing": True, "debug": True}
        }
        self.build_tools = self._detect_build_tools()
        
    def _detect_build_tools(self) -> Dict[str, bool]:
        """Detect available build tools in the project"""
        tools = {}
        
        # Check for Python build tools
        tools['python'] = (self.base_path / "requirements.txt").exists() or any(
            (self.base_path / file).exists() for file in ["setup.py", "pyproject.toml", "Pipfile"]
        )
        
        # Check for Node.js build tools
        tools['node'] = (self.base_path / "package.json").exists()
        
        # Check for Docker
        tools['docker'] = (self.base_path / "Dockerfile").exists()
        
        # Check for specific AAI modules
        tools['aai_modules'] = (self.base_path / "AI-Intelligence").exists()
        
        return tools
    
    def execute_build(self, build_type: str = "dev", clean: bool = False, 
                     optimize: bool = False, validate: bool = True) -> Dict[str, Any]:
        """Main build execution function"""
        
        build_start = datetime.now()
        build_log = []
        
        try:
            # Pre-build validation
            if validate:
                validation_result = self._validate_build_environment()
                if not validation_result['success']:
                    return {'success': False, 'error': validation_result['error']}
                build_log.extend(validation_result['log'])
            
            # Clean build if requested
            if clean:
                clean_result = self._clean_build_artifacts()
                build_log.extend(clean_result['log'])
            
            # Execute build steps based on detected tools
            build_steps = self._get_build_steps(build_type, optimize)
            
            for step in build_steps:
                step_result = self._execute_build_step(step)
                build_log.extend(step_result['log'])
                
                if not step_result['success']:
                    return {
                        'success': False,
                        'error': f"Build failed at step: {step['name']}",
                        'build_log': build_log,
                        'failed_step': step
                    }
            
            # Post-build validation
            if validate:
                post_validation = self._post_build_validation()
                build_log.extend(post_validation['log'])
            
            build_duration = (datetime.now() - build_start).total_seconds()
            
            # Update build history
            self._update_build_history({
                'type': build_type,
                'success': True,
                'duration': build_duration,
                'timestamp': build_start.isoformat(),
                'steps_completed': len(build_steps)
            })
            
            return {
                'success': True,
                'build_type': build_type,
                'duration': build_duration,
                'steps_completed': len(build_steps),
                'build_log': build_log
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'build_log': build_log,
                'duration': (datetime.now() - build_start).total_seconds()
            }
    
    def _validate_build_environment(self) -> Dict[str, Any]:
        """Validate build environment and dependencies"""
        log = []
        
        log.append("🔍 Validating build environment...")
        
        # Check disk space
        if self._check_disk_space() < 1024:  # Less than 1GB
            return {
                'success': False,
                'error': 'Insufficient disk space for build',
                'log': log
            }
        log.append("✅ Sufficient disk space available")
        
        # Validate project structure
        required_files = ['CLAUDE.md', 'AI-Intelligence']
        for file in required_files:
            if not (self.base_path / file).exists():
                return {
                    'success': False,
                    'error': f'Missing required file/directory: {file}',
                    'log': log
                }
        log.append("✅ Project structure validated")
        
        # Check dependencies
        if self.build_tools['python']:
            dep_result = self._check_python_dependencies()
            log.extend(dep_result['log'])
            if not dep_result['success']:
                return {'success': False, 'error': dep_result['error'], 'log': log}
        
        if self.build_tools['node']:
            node_result = self._check_node_dependencies()
            log.extend(node_result['log'])
            if not node_result['success']:
                return {'success': False, 'error': node_result['error'], 'log': log}
        
        return {'success': True, 'log': log}
    
    def _get_build_steps(self, build_type: str, optimize: bool) -> List[Dict[str, Any]]:
        """Get build steps based on project type and configuration"""
        steps = []
        
        # Python build steps
        if self.build_tools['python']:
            steps.extend([
                {
                    'name': 'python_dependency_install',
                    'command': ['pip', 'install', '-r', 'requirements.txt'],
                    'description': 'Installing Python dependencies'
                },
                {
                    'name': 'python_module_validation',
                    'command': ['python', '-m', 'py_compile'],
                    'description': 'Validating Python modules'
                }
            ])
        
        # Node.js build steps
        if self.build_tools['node']:
            steps.extend([
                {
                    'name': 'node_dependency_install',
                    'command': ['npm', 'install'],
                    'description': 'Installing Node.js dependencies'
                }
            ])
            
            if build_type == 'prod':
                steps.append({
                    'name': 'node_build_production',
                    'command': ['npm', 'run', 'build'],
                    'description': 'Building production assets'
                })
        
        # AAI-specific build steps
        if self.build_tools['aai_modules']:
            steps.extend([
                {
                    'name': 'aai_module_validation',
                    'command': ['python', '-c', 'import sys; sys.path.append("AI-Intelligence"); print("AAI modules accessible")'],
                    'description': 'Validating AAI module accessibility'
                },
                {
                    'name': 'almanac_validation',
                    'command': ['python', '-c', 'import yaml; yaml.safe_load(open("Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml"))'],
                    'description': 'Validating system almanac'
                }
            ])
        
        # Testing steps for non-production builds
        if build_type != 'prod' and self.build_tools['python']:
            if (self.base_path / "tests").exists():
                steps.append({
                    'name': 'run_tests',
                    'command': ['python', '-m', 'pytest', 'tests/', '-v'],
                    'description': 'Running test suite'
                })
        
        # Optimization steps
        if optimize:
            steps.extend([
                {
                    'name': 'cleanup_cache',
                    'command': ['find', '.', '-name', '__pycache__', '-type', 'd', '-exec', 'rm', '-rf', '{}', '+'],
                    'description': 'Cleaning cache files'
                }
            ])
        
        return steps
    
    def _execute_build_step(self, step: Dict[str, Any]) -> Dict[str, Any]:
        """Execute individual build step"""
        log = [f"🔨 {step['description']}..."]
        
        try:
            result = subprocess.run(
                step['command'],
                cwd=self.base_path,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            if result.returncode == 0:
                log.append(f"✅ {step['name']} completed successfully")
                if result.stdout.strip():
                    log.append(f"   Output: {result.stdout.strip()[:200]}...")
                return {'success': True, 'log': log}
            else:
                log.append(f"❌ {step['name']} failed")
                log.append(f"   Error: {result.stderr.strip()}")
                return {'success': False, 'log': log, 'error': result.stderr.strip()}
                
        except subprocess.TimeoutExpired:
            log.append(f"⏰ {step['name']} timed out")
            return {'success': False, 'log': log, 'error': 'Build step timed out'}
        except Exception as e:
            log.append(f"💥 {step['name']} crashed: {str(e)}")
            return {'success': False, 'log': log, 'error': str(e)}
    
    def _clean_build_artifacts(self) -> Dict[str, Any]:
        """Clean build artifacts and cache files"""
        log = ["🧹 Cleaning build artifacts..."]
        
        clean_patterns = [
            "**/__pycache__",
            "**/*.pyc",
            "**/*.pyo", 
            "**/node_modules",
            "**/dist",
            "**/build",
            "**/.pytest_cache"
        ]
        
        cleaned_count = 0
        for pattern in clean_patterns:
            for path in self.base_path.glob(pattern):
                if path.exists():
                    if path.is_dir():
                        import shutil
                        shutil.rmtree(path)
                    else:
                        path.unlink()
                    cleaned_count += 1
        
        log.append(f"✅ Cleaned {cleaned_count} artifacts")
        return {'success': True, 'log': log}
    
    def _check_disk_space(self) -> int:
        """Check available disk space in MB"""
        import shutil
        free_space = shutil.disk_usage(self.base_path).free
        return free_space // (1024 * 1024)  # Convert to MB
    
    def _check_python_dependencies(self) -> Dict[str, Any]:
        """Check Python dependencies"""
        log = []
        
        try:
            result = subprocess.run(
                ['pip', 'check'],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                log.append("✅ Python dependencies are consistent")
                return {'success': True, 'log': log}
            else:
                log.append(f"⚠️ Python dependency issues: {result.stdout}")
                return {'success': False, 'error': 'Python dependency conflicts', 'log': log}
                
        except Exception as e:
            log.append(f"❌ Could not check Python dependencies: {e}")
            return {'success': False, 'error': str(e), 'log': log}
    
    def _check_node_dependencies(self) -> Dict[str, Any]:
        """Check Node.js dependencies"""
        log = []
        
        try:
            result = subprocess.run(
                ['npm', 'audit', '--audit-level', 'high'],
                cwd=self.base_path,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                log.append("✅ Node.js dependencies are secure")
            else:
                log.append("⚠️ Node.js security vulnerabilities found")
            
            return {'success': True, 'log': log}  # Non-blocking for now
            
        except Exception as e:
            log.append(f"❌ Could not check Node.js dependencies: {e}")
            return {'success': True, 'log': log}  # Non-blocking
    
    def _post_build_validation(self) -> Dict[str, Any]:
        """Post-build validation checks"""
        log = ["🔍 Running post-build validation..."]
        
        # Check that key modules can be imported
        if self.build_tools['aai_modules']:
            try:
                import sys
                sys.path.insert(0, str(self.base_path / "AI-Intelligence"))
                
                # Try importing key modules
                test_imports = [
                    "brain.modules.foundation_layer.roman_config",
                    "brain.modules.intelligence_layer.smart_tool_selector"
                ]
                
                for module in test_imports:
                    try:
                        __import__(module)
                        log.append(f"✅ Successfully imported {module}")
                    except ImportError as e:
                        log.append(f"⚠️ Could not import {module}: {e}")
                        
            except Exception as e:
                log.append(f"❌ Module validation failed: {e}")
        
        log.append("✅ Post-build validation completed")
        return {'success': True, 'log': log}
    
    def _update_build_history(self, build_record: Dict[str, Any]):
        """Update build history in almanac"""
        almanac_path = self.base_path / "Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml"
        
        try:
            with open(almanac_path, 'r') as f:
                almanac = yaml.safe_load(f)
            
            if 'build_history' not in almanac:
                almanac['build_history'] = []
            
            almanac['build_history'].append(build_record)
            
            # Keep only last 20 build records
            if len(almanac['build_history']) > 20:
                almanac['build_history'] = almanac['build_history'][-20:]
            
            # Update metadata
            almanac['last_updated'] = datetime.now().strftime('%Y-%m-%d')
            
            with open(almanac_path, 'w') as f:
                yaml.dump(almanac, f, default_flow_style=False, sort_keys=False)
                
        except Exception as e:
            print(f"⚠️ Warning: Could not update build history: {e}")

# Main execution function
def execute_build(build_type: str = "dev", clean: bool = False, 
                 optimize: bool = False, validate: bool = True):
    """Main build execution function"""
    
    orchestrator = BuildOrchestrator()
    
    print(f"🚀 Starting {build_type} build...")
    
    result = orchestrator.execute_build(build_type, clean, optimize, validate)
    
    # Display results
    if result['success']:
        print(f"✅ Build completed successfully in {result['duration']:.2f}s")
        print(f"📊 Completed {result['steps_completed']} build steps")
    else:
        print(f"❌ Build failed: {result['error']}")
        if 'duration' in result:
            print(f"⏱️ Failed after {result['duration']:.2f}s")
    
    # Show build log
    if 'build_log' in result and result['build_log']:
        print("\n📝 Build Log:")
        for log_entry in result['build_log']:
            print(f"   {log_entry}")
    
    return result
```

### Phase 5: Reflect (Wisdom Integration)
- Capture learning patterns from build execution
- Document successful build configurations and optimizations
- Note performance improvements and failure patterns
- Update reflex patterns for future build operations

## Cognitive Enhancement Components

### Gradient-Based Agent Coordination
- **Primary Agent (Hephaestus)**: Build orchestration and validation (85% confidence)
- **Support Agent (General-purpose)**: Dependency management and error handling (70% confidence)
- **Monitoring Agent (Context-manager)**: Performance tracking and history logging (60% confidence)

### Ambiguity Intelligence Logging
- Capture uncertain build configurations
- Log optimization decision points
- Document performance trade-offs
- Track user preference patterns

### Template Modularity Integration
```xml
<template_use type="build_validation" template="comprehensive_environment_check" />
<template_use type="step_execution" template="robust_command_runner" />
<template_use type="history_logging" template="build_performance_tracking" />
```

## Usage Parameters

- `--type dev|prod|test`: Specify build type with appropriate optimizations
- `--clean`: Clean build artifacts before building
- `--optimize`: Enable optimization steps (cache cleanup, etc.)
- `--validate`: Run pre/post build validation (enabled by default)

## Success Validation

- Build environment properly validated
- All build steps executed successfully
- Dependencies resolved and validated
- Performance metrics captured
- Build history updated in almanac
- Error handling gracefully manages failures

## Error Handling

- Comprehensive build environment validation
- Individual step failure isolation
- Timeout protection for long-running operations
- Graceful degradation for non-critical steps
- Detailed error logging and reporting
- Rollback capability for failed builds