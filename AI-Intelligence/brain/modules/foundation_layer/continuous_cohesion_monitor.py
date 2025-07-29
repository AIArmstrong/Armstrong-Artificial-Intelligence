#!/usr/bin/env python3
"""
Continuous Cohesion Monitor - Ultrathink Enhancement
Real-time monitoring and auto-correction of system cohesion post-migration
Prevents fragmentation and ensures unified neural intelligence organism
"""

import json
import time
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Set, Optional, Tuple
import logging
from dataclasses import dataclass, asdict
from collections import defaultdict
import subprocess
import hashlib

@dataclass
class CohesionStatus:
    """System cohesion status snapshot"""
    timestamp: str
    overall_cohesion_score: float
    isolated_modules: List[str]
    disconnected_pathways: List[Tuple[str, str]]
    auto_corrections_applied: int
    neural_connectivity_health: float
    system_integrity_score: float

@dataclass
class IsolationAlert:
    """Alert for detected module isolation"""
    timestamp: str
    module_name: str
    isolation_type: str  # 'import_failure', 'pathway_broken', 'neural_disconnect'
    severity_level: str  # 'critical', 'warning', 'info'
    auto_correction_available: bool
    correction_strategy: str

class ContinuousCohesionMonitor:
    """
    Ultrathink Continuous Cohesion Monitoring System
    
    Features:
    - Real-time isolation detection (every 5 minutes)
    - Automated neural pathway reconnection
    - Intelligent conflict resolution
    - Self-healing system architecture
    - Cohesion degradation prevention
    """
    
    def __init__(self, aai_root_path: str = "/mnt/c/Users/Brandon/AAI"):
        self.aai_root = Path(aai_root_path)
        self.brain_path = self.aai_root / "brain"
        self.modules_path = self.brain_path / "modules"
        self.logs_path = self.brain_path / "logs"
        
        # Monitoring configuration  
        self.monitoring_interval = 300  # 5 minutes
        self.auto_correction_enabled = True
        self.neural_connectivity_threshold = 0.85
        self.isolation_detection_sensitivity = 0.90
        
        # Monitoring state
        self.monitoring_active = False
        self.monitoring_thread = None
        self.cohesion_history = []
        self.isolation_alerts = []
        
        # Module dependency graph
        self.dependency_graph = {}
        self.neural_pathways = {}
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Initialize monitoring
        self._initialize_monitoring_system()
        
    def _initialize_monitoring_system(self):
        """Initialize the continuous monitoring system"""
        self.logger.info("🔄 Initializing Continuous Cohesion Monitor...")
        
        # Load existing cohesion data
        self._load_cohesion_history()
        
        # Build initial dependency graph
        self._build_dependency_graph()
        
        # Map neural pathways
        self._map_neural_pathways()
        
        self.logger.info("✅ Continuous Cohesion Monitor initialized")
    
    def _load_cohesion_history(self):
        """Load historical cohesion monitoring data"""
        history_file = self.logs_path / "cohesion_monitoring_history.json"
        try:
            if history_file.exists():
                self.cohesion_history = json.loads(history_file.read_text())
            else:
                self.cohesion_history = []
        except Exception as e:
            self.logger.warning(f"Could not load cohesion history: {e}")
            self.cohesion_history = []
    
    def _build_dependency_graph(self):
        """Build comprehensive module dependency graph"""
        self.logger.info("📊 Building module dependency graph...")
        
        self.dependency_graph = {}
        
        if not self.modules_path.exists():
            self.logger.warning("Modules path does not exist")
            return
        
        # Analyze each Python module
        for module_file in self.modules_path.glob("*.py"):
            if module_file.name == "__init__.py":
                continue
                
            module_name = module_file.stem
            dependencies = self._extract_module_dependencies(module_file)
            
            self.dependency_graph[module_name] = {
                'file_path': str(module_file),
                'imports': dependencies['imports'],
                'internal_references': dependencies['internal_references'],
                'external_dependencies': dependencies['external_dependencies'],
                'dependency_count': len(dependencies['imports']),
                'cohesion_score': self._calculate_module_cohesion(dependencies)
            }
        
        self.logger.info(f"📈 Dependency graph built for {len(self.dependency_graph)} modules")
    
    def _extract_module_dependencies(self, module_file: Path) -> Dict:
        """Extract dependencies from a module file"""
        dependencies = {
            'imports': [],
            'internal_references': [],
            'external_dependencies': []
        }
        
        try:
            content = module_file.read_text(encoding='utf-8')
            lines = content.split('\n')
            
            for line in lines:
                line = line.strip()
                
                # Import statements
                if line.startswith('import ') or line.startswith('from '):
                    dependencies['imports'].append(line)
                    
                    # Classify as internal or external
                    if 'brain.' in line or '.brain' in line:
                        dependencies['internal_references'].append(line)
                    else:
                        dependencies['external_dependencies'].append(line)
                
                # Function/class references
                if 'brain.modules.' in line or '.brain.modules' in line:
                    dependencies['internal_references'].append(line)
                    
        except Exception as e:
            self.logger.warning(f"Could not analyze {module_file}: {e}")
        
        return dependencies
    
    def _calculate_module_cohesion(self, dependencies: Dict) -> float:
        """Calculate cohesion score for a module"""
        total_refs = len(dependencies['imports'])
        internal_refs = len(dependencies['internal_references'])
        
        if total_refs == 0:
            return 0.5  # Neutral score for modules with no dependencies
        
        # Cohesion is ratio of internal to total references
        cohesion = internal_refs / total_refs
        return min(cohesion, 1.0)
    
    def _map_neural_pathways(self):
        """Map neural connectivity pathways between modules"""
        self.logger.info("🧠 Mapping neural connectivity pathways...")
        
        self.neural_pathways = {}
        
        # Define neural keywords that indicate neural connections
        neural_keywords = [
            'neural', 'collaboration', 'orchestrat', 'coordinat', 'integrat',
            'intelligence', 'cognitive', 'semantic', 'fusion', 'amplif'
        ]
        
        for module_name, module_data in self.dependency_graph.items():
            neural_connections = []
            
            # Check if module has neural capabilities
            module_file = Path(module_data['file_path'])
            try:
                content = module_file.read_text(encoding='utf-8').lower()
                
                has_neural_features = any(keyword in content for keyword in neural_keywords)
                
                if has_neural_features:
                    # Find connections to other neural modules
                    for other_module, other_data in self.dependency_graph.items():
                        if other_module != module_name:
                            # Check for import relationships
                            for import_line in module_data['imports']:
                                if other_module in import_line:
                                    neural_connections.append({
                                        'target_module': other_module,
                                        'connection_type': 'import',
                                        'strength': 1.0
                                    })
                            
                            # Check for functional references
                            if other_module.replace('_', '') in content:
                                neural_connections.append({
                                    'target_module': other_module,
                                    'connection_type': 'reference',
                                    'strength': 0.7
                                })
                
                self.neural_pathways[module_name] = {
                    'is_neural': has_neural_features,
                    'connections': neural_connections,
                    'connectivity_score': len(neural_connections) * 0.1
                }
                
            except Exception as e:
                self.logger.warning(f"Could not map pathways for {module_name}: {e}")
                self.neural_pathways[module_name] = {
                    'is_neural': False,
                    'connections': [],
                    'connectivity_score': 0.0
                }
        
        neural_modules = sum(1 for p in self.neural_pathways.values() if p['is_neural'])
        self.logger.info(f"🧠 Mapped neural pathways for {neural_modules} neural modules")
    
    def detect_isolation(self) -> List[IsolationAlert]:
        """Detect isolated modules and broken pathways"""
        isolation_alerts = []
        
        # Check for import failures
        for module_name, module_data in self.dependency_graph.items():
            try:
                # Try to import the module to check for import failures
                import_success = self._test_module_import(module_name)
                
                if not import_success:
                    alert = IsolationAlert(
                        timestamp=datetime.now().isoformat(),
                        module_name=module_name,
                        isolation_type='import_failure',
                        severity_level='critical',
                        auto_correction_available=True,
                        correction_strategy='fix_import_paths'
                    )
                    isolation_alerts.append(alert)
                    
            except Exception as e:
                self.logger.debug(f"Import test failed for {module_name}: {e}")
        
        # Check for broken neural pathways
        for module_name, pathway_data in self.neural_pathways.items():
            if pathway_data['is_neural']:
                connectivity_score = pathway_data['connectivity_score']
                
                if connectivity_score < self.neural_connectivity_threshold:
                    alert = IsolationAlert(
                        timestamp=datetime.now().isoformat(),
                        module_name=module_name,
                        isolation_type='neural_disconnect',
                        severity_level='warning' if connectivity_score > 0.5 else 'critical',
                        auto_correction_available=True,
                        correction_strategy='reconnect_neural_pathways'
                    )
                    isolation_alerts.append(alert)
        
        # Check for dependency graph disconnections
        disconnected_modules = self._find_disconnected_modules()
        for module_name in disconnected_modules:
            alert = IsolationAlert(
                timestamp=datetime.now().isoformat(),
                module_name=module_name,
                isolation_type='pathway_broken',
                severity_level='warning',
                auto_correction_available=True,
                correction_strategy='rebuild_connections'
            )
            isolation_alerts.append(alert)
        
        return isolation_alerts
    
    def _test_module_import(self, module_name: str) -> bool:
        """Test if a module can be imported successfully"""
        try:
            import importlib
            import sys
            
            # Construct full module path
            full_module_path = f"brain.modules.{module_name}"
            
            # Try to import
            if full_module_path in sys.modules:
                # Module already loaded, consider it successful
                return True
            else:
                # Try to import
                spec = importlib.util.find_spec(full_module_path)
                return spec is not None
                
        except Exception:
            return False
    
    def _find_disconnected_modules(self) -> List[str]:
        """Find modules that are disconnected from the main dependency graph"""
        disconnected = []
        
        # Find modules with no internal references
        for module_name, module_data in self.dependency_graph.items():
            if len(module_data['internal_references']) == 0:
                # Check if any other modules reference this one
                referenced_by_others = False
                
                for other_name, other_data in self.dependency_graph.items():
                    if other_name != module_name:
                        for import_line in other_data['imports']:
                            if module_name in import_line:
                                referenced_by_others = True
                                break
                        if referenced_by_others:
                            break
                
                if not referenced_by_others:
                    disconnected.append(module_name)
        
        return disconnected
    
    def automated_reconnect(self, isolated_modules: List[str]) -> int:
        """Automatically reconnect isolated modules"""
        reconnections_made = 0
        
        for module_name in isolated_modules:
            try:
                success = self._reconnect_module(module_name)
                if success:
                    reconnections_made += 1
                    self.logger.info(f"🔌 Successfully reconnected module: {module_name}")
                else:
                    self.logger.warning(f"⚠️ Failed to reconnect module: {module_name}")
                    
            except Exception as e:
                self.logger.error(f"❌ Error reconnecting {module_name}: {e}")
        
        return reconnections_made
    
    def _reconnect_module(self, module_name: str) -> bool:
        """Attempt to reconnect an isolated module"""
        try:
            module_data = self.dependency_graph.get(module_name)
            if not module_data:
                return False
            
            module_file = Path(module_data['file_path'])
            if not module_file.exists():
                return False
            
            # Strategy 1: Fix import paths
            if self._fix_import_paths(module_file):
                self.logger.info(f"Fixed import paths for {module_name}")
                return True
            
            # Strategy 2: Add neural pathway connections
            if self._add_neural_connections(module_file, module_name):
                self.logger.info(f"Added neural connections for {module_name}")
                return True
            
            # Strategy 3: Update module references
            if self._update_module_references(module_file, module_name):
                self.logger.info(f"Updated references for {module_name}")
                return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Reconnection failed for {module_name}: {e}")
            return False
    
    def _fix_import_paths(self, module_file: Path) -> bool:
        """Fix import paths in a module"""
        try:
            content = module_file.read_text(encoding='utf-8')
            original_content = content
            
            # Common import path fixes
            fixes = [
                ('from brain.modules import', 'from brain.modules.'),
                ('import brain.modules', 'from brain.modules import'),
                ('sys.path.append', '# sys.path.append')  # Remove problematic path appends
            ]
            
            for old_pattern, new_pattern in fixes:
                if old_pattern in content:
                    content = content.replace(old_pattern, new_pattern)
            
            # Only write if changes were made
            if content != original_content:
                # Create backup
                backup_file = module_file.with_suffix('.py.backup')
                backup_file.write_text(original_content)
                
                # Write fixed content
                module_file.write_text(content)
                self.logger.info(f"Fixed import paths in {module_file.name}")
                return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Import path fix failed for {module_file}: {e}")
            return False
    
    def _add_neural_connections(self, module_file: Path, module_name: str) -> bool:
        """Add neural pathway connections to a module"""
        try:
            content = module_file.read_text(encoding='utf-8')
            
            # Check if module already has neural connections
            neural_keywords = ['neural', 'collaboration', 'orchestrat']
            has_neural = any(keyword in content.lower() for keyword in neural_keywords)
            
            if not has_neural:
                # Add basic neural connectivity imports
                neural_imports = '\n# Neural connectivity enhancements\ntry:\n    from brain.modules.neural_collaboration_graph import NeuralCollaborationGraph\n    neural_enhanced = True\nexcept ImportError:\n    neural_enhanced = False\n\n'
                
                # Find insertion point (after existing imports)
                lines = content.split('\n')
                insert_index = 0
                
                for i, line in enumerate(lines):
                    if line.strip().startswith('import ') or line.strip().startswith('from '):
                        insert_index = i + 1
                
                # Insert neural imports
                lines.insert(insert_index, neural_imports)
                
                # Write updated content
                updated_content = '\n'.join(lines)
                module_file.write_text(updated_content)
                
                self.logger.info(f"Added neural connections to {module_name}")
                return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Neural connection addition failed for {module_name}: {e}")
            return False
    
    def _update_module_references(self, module_file: Path, module_name: str) -> bool:
        """Update module references to improve connectivity"""
        try:
            # This is a more conservative approach - just ensure the module
            # is properly documented in the dependency graph
            
            # Update the dependency graph entry
            if module_name in self.dependency_graph:
                # Refresh dependencies
                dependencies = self._extract_module_dependencies(module_file)
                self.dependency_graph[module_name].update({
                    'imports': dependencies['imports'],
                    'internal_references': dependencies['internal_references'],
                    'external_dependencies': dependencies['external_dependencies'],
                    'cohesion_score': self._calculate_module_cohesion(dependencies),
                    'last_updated': datetime.now().isoformat()
                })
                
                return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Reference update failed for {module_name}: {e}")
            return False
    
    def measure_system_cohesion(self) -> CohesionStatus:
        """Measure current system cohesion status"""
        
        # Calculate overall cohesion score
        if self.dependency_graph:
            cohesion_scores = [data['cohesion_score'] for data in self.dependency_graph.values()]
            overall_cohesion = sum(cohesion_scores) / len(cohesion_scores)
        else:
            overall_cohesion = 0.0
        
        # Detect isolated modules
        isolation_alerts = self.detect_isolation()
        isolated_modules = [alert.module_name for alert in isolation_alerts]
        
        # Calculate neural connectivity health
        if self.neural_pathways:
            neural_scores = [data['connectivity_score'] for data in self.neural_pathways.values() 
                           if data['is_neural']]
            neural_health = sum(neural_scores) / len(neural_scores) if neural_scores else 0.0
        else:
            neural_health = 0.0
        
        # Find disconnected pathways
        disconnected_pathways = []
        for module_name, module_data in self.dependency_graph.items():
            for import_line in module_data['imports']:
                # Simple heuristic for broken pathways
                if 'brain.modules.' in import_line:
                    target_module = import_line.split('brain.modules.')[-1].split()[0]
                    if target_module not in self.dependency_graph:
                        disconnected_pathways.append((module_name, target_module))
        
        # Calculate system integrity
        total_modules = len(self.dependency_graph)
        isolated_count = len(isolated_modules)
        integrity_score = (total_modules - isolated_count) / total_modules if total_modules > 0 else 0.0
        
        cohesion_status = CohesionStatus(
            timestamp=datetime.now().isoformat(),
            overall_cohesion_score=overall_cohesion,
            isolated_modules=isolated_modules,
            disconnected_pathways=disconnected_pathways,
            auto_corrections_applied=0,  # Will be updated during correction
            neural_connectivity_health=neural_health,
            system_integrity_score=integrity_score
        )
        
        return cohesion_status
    
    def continuous_validation_loop(self):
        """Main continuous validation loop"""
        self.logger.info("🔄 Starting continuous cohesion validation loop...")
        self.monitoring_active = True
        
        while self.monitoring_active:
            try:
                # Measure current cohesion
                cohesion_status = self.measure_system_cohesion()
                
                # Log current status
                self.logger.info(f"📊 Cohesion Status: {cohesion_status.overall_cohesion_score:.2f}")
                self.logger.info(f"🧠 Neural Health: {cohesion_status.neural_connectivity_health:.2f}")
                self.logger.info(f"🔗 System Integrity: {cohesion_status.system_integrity_score:.2f}")
                
                # Check for isolation issues
                if cohesion_status.isolated_modules:
                    self.logger.warning(f"⚠️ Isolated modules detected: {len(cohesion_status.isolated_modules)}")
                    
                    if self.auto_correction_enabled:
                        corrections_made = self.automated_reconnect(cohesion_status.isolated_modules)
                        cohesion_status.auto_corrections_applied = corrections_made
                        
                        if corrections_made > 0:
                            self.logger.info(f"🔧 Applied {corrections_made} auto-corrections")
                            
                            # Re-measure after corrections
                            cohesion_status = self.measure_system_cohesion()
                
                # Save cohesion status
                self.cohesion_history.append(asdict(cohesion_status))
                self._save_cohesion_status(cohesion_status)
                
                # Check for critical issues
                if cohesion_status.system_integrity_score < 0.80:
                    self.logger.error(f"🚨 CRITICAL: System integrity below 80%!")
                    self._trigger_emergency_cohesion_repair()
                
                # Wait before next check
                time.sleep(self.monitoring_interval)
                
            except Exception as e:
                self.logger.error(f"❌ Error in continuous validation loop: {e}")
                time.sleep(60)  # Wait 1 minute before retrying
                continue
        
        self.logger.info("✅ Continuous cohesion validation loop stopped")
    
    def _save_cohesion_status(self, cohesion_status: CohesionStatus):
        """Save cohesion status to logs"""
        status_file = self.logs_path / "cohesion_status.json"
        status_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(status_file, 'w') as f:
            json.dump(asdict(cohesion_status), f, indent=2)
        
        # Update history
        history_file = self.logs_path / "cohesion_monitoring_history.json"
        with open(history_file, 'w') as f:
            json.dump(self.cohesion_history, f, indent=2)
    
    def _trigger_emergency_cohesion_repair(self):
        """Trigger emergency cohesion repair procedures"""
        self.logger.info("🚨 Triggering emergency cohesion repair...")
        
        try:
            # Rebuild dependency graph
            self._build_dependency_graph()
            
            # Remap neural pathways
            self._map_neural_pathways()
            
            # Force reconnection of all isolated modules
            isolation_alerts = self.detect_isolation()
            isolated_modules = [alert.module_name for alert in isolation_alerts]
            
            if isolated_modules:
                corrections_made = self.automated_reconnect(isolated_modules)
                self.logger.info(f"🔧 Emergency repair: {corrections_made} corrections applied")
            
            self.logger.info("✅ Emergency cohesion repair completed")
            
        except Exception as e:
            self.logger.error(f"❌ Emergency cohesion repair failed: {e}")
    
    def start_monitoring(self):
        """Start continuous cohesion monitoring in background thread"""
        if self.monitoring_active:
            self.logger.warning("Monitoring already active")
            return
        
        self.monitoring_thread = threading.Thread(
            target=self.continuous_validation_loop,
            daemon=True
        )
        self.monitoring_thread.start()
        
        self.logger.info("🚀 Continuous cohesion monitoring started")
    
    def stop_monitoring(self):
        """Stop continuous cohesion monitoring"""
        self.monitoring_active = False
        
        if self.monitoring_thread and self.monitoring_thread.is_alive():
            self.monitoring_thread.join(timeout=10)
        
        self.logger.info("⏹️ Continuous cohesion monitoring stopped")
    
    def get_cohesion_report(self) -> Dict:
        """Generate comprehensive cohesion report"""
        current_status = self.measure_system_cohesion()
        
        report = {
            'generation_timestamp': datetime.now().isoformat(),
            'current_status': asdict(current_status),
            'monitoring_configuration': {
                'monitoring_interval_seconds': self.monitoring_interval,
                'auto_correction_enabled': self.auto_correction_enabled,
                'neural_connectivity_threshold': self.neural_connectivity_threshold,
                'isolation_detection_sensitivity': self.isolation_detection_sensitivity
            },
            'system_health': {
                'overall_cohesion_score': current_status.overall_cohesion_score,
                'neural_connectivity_health': current_status.neural_connectivity_health,
                'system_integrity_score': current_status.system_integrity_score,
                'health_grade': self._calculate_health_grade(current_status)
            },
            'dependency_graph_stats': {
                'total_modules': len(self.dependency_graph),
                'neural_modules': sum(1 for p in self.neural_pathways.values() if p['is_neural']),
                'average_cohesion': sum(d['cohesion_score'] for d in self.dependency_graph.values()) / len(self.dependency_graph) if self.dependency_graph else 0.0
            },
            'recommendations': self._generate_recommendations(current_status)
        }
        
        return report
    
    def _calculate_health_grade(self, status: CohesionStatus) -> str:
        """Calculate overall system health grade"""
        avg_score = (status.overall_cohesion_score + status.neural_connectivity_health + status.system_integrity_score) / 3
        
        if avg_score >= 0.90:
            return "EXCELLENT"
        elif avg_score >= 0.80:
            return "GOOD"
        elif avg_score >= 0.70:
            return "FAIR"
        elif avg_score >= 0.60:
            return "POOR"
        else:
            return "CRITICAL"
    
    def _generate_recommendations(self, status: CohesionStatus) -> List[str]:
        """Generate recommendations based on cohesion status"""
        recommendations = []
        
        if status.overall_cohesion_score < 0.80:
            recommendations.append("Increase internal module references to improve cohesion")
        
        if status.neural_connectivity_health < 0.85:
            recommendations.append("Strengthen neural pathway connections between modules")
        
        if status.system_integrity_score < 0.90:
            recommendations.append("Address isolated modules to improve system integrity")
        
        if len(status.isolated_modules) > 0:
            recommendations.append(f"Reconnect {len(status.isolated_modules)} isolated modules")
        
        if len(status.disconnected_pathways) > 0:
            recommendations.append(f"Repair {len(status.disconnected_pathways)} disconnected pathways")
        
        if not recommendations:
            recommendations.append("System cohesion is optimal - maintain current configuration")
        
        return recommendations

def main():
    """Main execution for Continuous Cohesion Monitor"""
    monitor = ContinuousCohesionMonitor()
    
    print("🔄 Continuous Cohesion Monitor - Ultrathink Enhancement")
    print("=" * 60)
    
    # Generate initial cohesion report
    report = monitor.get_cohesion_report()
    
    print(f"📊 System Health Report:")
    print(f"   Overall Cohesion: {report['current_status']['overall_cohesion_score']:.2f}")
    print(f"   Neural Health: {report['current_status']['neural_connectivity_health']:.2f}")
    print(f"   System Integrity: {report['current_status']['system_integrity_score']:.2f}")
    print(f"   Health Grade: {report['system_health']['health_grade']}")
    print(f"   Isolated Modules: {len(report['current_status']['isolated_modules'])}")
    
    # Save report
    report_file = "cohesion_system_report.json"
    with open(report_file, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"📄 Full report saved to: {report_file}")
    
    return report

if __name__ == "__main__":
    main()