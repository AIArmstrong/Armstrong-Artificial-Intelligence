#!/usr/bin/env python3
"""
AI-Managed Migration Assistant - Intelligent AAI System Migration
Orchestrates migration from WSL mount to native Windows filesystem with predictive analytics
"""

import json
import os
import sys
import shutil
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Set
import logging
from dataclasses import dataclass, asdict
from collections import defaultdict
import hashlib

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

try:
    from module_vitality_scorer import ModuleVitalityScorer, ModuleVitalityScore
except ImportError:
    print("Warning: Could not import ModuleVitalityScorer")

@dataclass
class MigrationPrediction:
    """Predictive analytics for migration success"""
    module_name: str
    success_probability: float
    predicted_issues: List[str]
    recommended_actions: List[str]
    dependency_risk: float
    performance_impact: float

@dataclass
class MigrationPlan:
    """Comprehensive migration execution plan"""
    source_path: str
    target_path: str
    essential_modules: List[str]
    high_priority_modules: List[str]
    archive_candidates: List[str]
    migration_order: List[str]
    estimated_duration: int  # minutes
    risk_assessment: Dict[str, float]
    validation_steps: List[str]

class AIMigrationAssistant:
    """
    Intelligent Migration Assistant with Predictive Analytics
    
    Features:
    - Historical usage pattern analysis
    - Future usage prediction
    - Intelligent conflict resolution
    - Performance optimization
    - Risk mitigation
    - Automated validation
    """
    
    def __init__(self, 
                 source_path: str = "/mnt/c/Users/Brandon/AAI",
                 target_path: str = "/mnt/c/Users/Brandon/AAI"):
        self.source_path = Path(source_path)
        self.target_path = Path(target_path)
        
        # Initialize components
        self.vitality_scorer = ModuleVitalityScorer(str(self.source_path))
        self.migration_history = self._load_migration_history()
        self.performance_tracker = {}
        
        # Migration configuration
        self.config = {
            'redundancy_threshold': 0.05,
            'success_probability_threshold': 0.80,
            'max_parallel_operations': 4,
            'backup_enabled': True,
            'validation_enabled': True,
            'wsl_optimization': True
        }
        
        # Configure logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        self.logger = logging.getLogger(__name__)
        
    def _load_migration_history(self) -> Dict:
        """Load historical migration data for predictive analytics"""
        history_file = self.source_path / "brain" / "logs" / "migration_history.json"
        try:
            if history_file.exists():
                return json.loads(history_file.read_text())
            return {"migrations": [], "performance_data": {}}
        except Exception as e:
            self.logger.warning(f"Could not load migration history: {e}")
            return {"migrations": [], "performance_data": {}}
    
    def analyze_usage_patterns(self) -> Dict:
        """Analyze historical usage patterns for predictive modeling"""
        patterns = {
            'daily_usage': defaultdict(int),
            'module_correlations': defaultdict(list),
            'error_patterns': defaultdict(int),
            'performance_trends': defaultdict(list)
        }
        
        # Analyze queue data for usage patterns
        queue_data = self.vitality_scorer.queue_data
        
        for task in queue_data.get("completed", []):
            if 'completed' in task:
                try:
                    completion_date = datetime.fromisoformat(task['completed'].replace('Z', '+00:00'))
                    day_of_week = completion_date.strftime('%A')
                    patterns['daily_usage'][day_of_week] += 1
                except Exception:
                    continue
        
        # Analyze log patterns
        for log_name, log_content in self.vitality_scorer.log_data.items():
            # Extract error patterns
            if 'ERROR' in log_content:
                error_count = log_content.count('ERROR')
                patterns['error_patterns'][log_name] = error_count
        
        return patterns
    
    def predict_future_usage(self, module_name: str) -> Dict:
        """Predict future usage patterns for a module"""
        usage_patterns = self.analyze_usage_patterns()
        
        # Historical usage analysis
        historical_usage = 0
        for task in self.vitality_scorer.queue_data.get("completed", []):
            task_text = f"{task.get('title', '')} {task.get('description', '')}"
            if module_name.replace('_', '-') in task_text or module_name.replace('-', '_') in task_text:
                historical_usage += 1
        
        # Predict future usage based on trends
        base_usage_score = min(historical_usage * 0.1, 1.0)
        
        # Apply trend multipliers
        trend_multiplier = 1.0
        
        # Innovation modules likely to have increased usage
        innovation_keywords = ['neural', 'semantic', 'intelligence', 'enhanced', 'v2']
        if any(keyword in module_name.lower() for keyword in innovation_keywords):
            trend_multiplier = 1.5
        
        # Legacy modules likely to have decreased usage
        legacy_keywords = ['old', 'legacy', 'deprecated', 'backup']
        if any(keyword in module_name.lower() for keyword in legacy_keywords):
            trend_multiplier = 0.3
        
        predicted_usage = base_usage_score * trend_multiplier
        
        return {
            'historical_usage': historical_usage,
            'base_score': base_usage_score,
            'trend_multiplier': trend_multiplier,
            'predicted_usage': min(predicted_usage, 1.0),
            'confidence': 0.75 if historical_usage > 0 else 0.45
        }
    
    def generate_migration_predictions(self, module_scores: List[ModuleVitalityScore]) -> List[MigrationPrediction]:
        """Generate AI predictions for migration success"""
        predictions = []
        
        for score in module_scores:
            # Predict success probability
            success_factors = [
                score.total_score,
                score.error_score,
                1.0 - score.redundancy_penalty,
                score.critical_dependency_score
            ]
            
            success_probability = sum(success_factors) / len(success_factors)
            
            # Predict potential issues
            predicted_issues = []
            if score.error_score < 0.7:
                predicted_issues.append("Historical stability issues detected")
            if score.redundancy_penalty > 0.3:
                predicted_issues.append("Potential redundancy conflicts")
            if score.critical_dependency_score < 0.2:
                predicted_issues.append("Low integration with core systems")
            
            # Generate recommendations
            recommended_actions = []
            if success_probability < 0.6:
                recommended_actions.append("Require manual validation")
            if score.redundancy_penalty > 0.5:
                recommended_actions.append("Archive instead of migrate")
            if score.critical_dependency_score > 0.8:
                recommended_actions.append("Migrate with high priority")
            
            # Calculate dependency risk
            dependency_risk = max(0.0, 0.5 - score.critical_dependency_score)
            
            # Predict performance impact
            usage_prediction = self.predict_future_usage(score.module_name)
            performance_impact = usage_prediction['predicted_usage'] * success_probability
            
            prediction = MigrationPrediction(
                module_name=score.module_name,
                success_probability=success_probability,
                predicted_issues=predicted_issues,
                recommended_actions=recommended_actions,
                dependency_risk=dependency_risk,
                performance_impact=performance_impact
            )
            
            predictions.append(prediction)
        
        return predictions
    
    def create_migration_plan(self, 
                            module_scores: List[ModuleVitalityScore],
                            predictions: List[MigrationPrediction]) -> MigrationPlan:
        """Create comprehensive migration plan with optimization"""
        
        # Categorize modules based on scores and predictions
        essential_modules = []
        high_priority_modules = []
        archive_candidates = []
        
        for score, prediction in zip(module_scores, predictions):
            if (score.migration_priority == "ESSENTIAL" or 
                (score.migration_priority == "HIGH" and prediction.success_probability > 0.8)):
                essential_modules.append(score.file_path)
            elif (score.migration_priority == "HIGH" or 
                  (score.migration_priority == "MEDIUM" and prediction.success_probability > 0.7)):
                high_priority_modules.append(score.file_path)
            else:
                archive_candidates.append(score.file_path)
        
        # Optimize migration order based on dependencies
        migration_order = self._optimize_migration_order(essential_modules + high_priority_modules)
        
        # Estimate duration
        base_time_per_file = 2  # minutes
        total_files = len(essential_modules) + len(high_priority_modules)
        estimated_duration = total_files * base_time_per_file
        
        # Risk assessment
        risk_assessment = {
            'dependency_conflicts': sum(p.dependency_risk for p in predictions) / len(predictions),
            'performance_degradation': max(0.0, 1.0 - sum(p.performance_impact for p in predictions) / len(predictions)),
            'migration_failure': 1.0 - sum(p.success_probability for p in predictions) / len(predictions),
            'data_loss': 0.05 if self.config['backup_enabled'] else 0.25
        }
        
        # Validation steps
        validation_steps = [
            "Pre-migration backup creation",
            "Source system integrity check",
            "Target directory preparation",
            "File permission validation",
            "Dependency graph verification",
            "Post-migration functionality test",
            "Performance benchmark comparison",
            "System cohesion validation"
        ]
        
        return MigrationPlan(
            source_path=str(self.source_path),
            target_path=str(self.target_path),
            essential_modules=essential_modules,
            high_priority_modules=high_priority_modules,
            archive_candidates=archive_candidates,
            migration_order=migration_order,
            estimated_duration=estimated_duration,
            risk_assessment=risk_assessment,
            validation_steps=validation_steps
        )
    
    def _optimize_migration_order(self, file_paths: List[str]) -> List[str]:
        """Optimize migration order based on dependencies"""
        # Simple dependency-aware ordering
        # Core modules first, then supporting modules
        
        core_patterns = [
            'claude', 'roman', 'config', 'validation', 'orchestrat',
            'intelligence', 'bridge', 'dispatch'
        ]
        
        supporting_patterns = [
            'analyzer', 'research', 'example', 'template', 'tool'
        ]
        
        core_files = []
        supporting_files = []
        other_files = []
        
        for file_path in file_paths:
            file_name = Path(file_path).name.lower()
            
            if any(pattern in file_name for pattern in core_patterns):
                core_files.append(file_path)
            elif any(pattern in file_name for pattern in supporting_patterns):
                supporting_files.append(file_path)
            else:
                other_files.append(file_path)
        
        # Sort each category alphabetically for consistency
        core_files.sort()
        supporting_files.sort()
        other_files.sort()
        
        return core_files + supporting_files + other_files
    
    def prepare_migration_environment(self) -> bool:
        """Prepare the migration environment with WSL2 optimization"""
        try:
            self.logger.info("🔧 Preparing migration environment...")
            
            # Create target directory structure
            target_path = Path(self.target_path)
            
            # Backup existing target if it exists
            if target_path.exists() and self.config['backup_enabled']:
                backup_path = target_path.parent / f"AAI_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                self.logger.info(f"Creating backup at: {backup_path}")
                shutil.copytree(target_path, backup_path)
            
            # Ensure target directory exists
            target_path.mkdir(parents=True, exist_ok=True)
            
            # WSL2 optimization
            if self.config['wsl_optimization']:
                self._apply_wsl_optimizations()
            
            self.logger.info("✅ Migration environment prepared successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Failed to prepare migration environment: {e}")
            return False
    
    def _apply_wsl_optimizations(self):
        """Apply WSL2-specific optimizations"""
        try:
            # Set optimal file permissions
            os.chmod(self.target_path, 0o755)
            
            # Configure git for WSL2 if .git exists
            git_config_path = self.target_path / ".git" / "config"
            if git_config_path.exists():
                subprocess.run([
                    "git", "config", "--local", "core.filemode", "false"
                ], cwd=self.target_path, check=False)
            
            self.logger.info("🚀 WSL2 optimizations applied")
            
        except Exception as e:
            self.logger.warning(f"WSL2 optimization warning: {e}")
    
    def execute_migration(self, migration_plan: MigrationPlan) -> Dict:
        """Execute the migration plan with real-time monitoring"""
        migration_results = {
            'start_time': datetime.now().isoformat(),
            'status': 'in_progress',
            'migrated_files': [],
            'failed_files': [],
            'warnings': [],
            'performance_metrics': {}
        }
        
        try:
            self.logger.info("🚀 Starting AI-managed migration...")
            
            # Prepare environment
            if not self.prepare_migration_environment():
                raise Exception("Failed to prepare migration environment")
            
            # Execute migration in optimized order
            total_files = len(migration_plan.migration_order)
            
            for i, file_path in enumerate(migration_plan.migration_order, 1):
                try:
                    self.logger.info(f"📁 Migrating {i}/{total_files}: {Path(file_path).name}")
                    
                    # Calculate relative path
                    relative_path = Path(file_path).relative_to(self.source_path)
                    target_file = self.target_path / relative_path
                    
                    # Ensure target directory exists
                    target_file.parent.mkdir(parents=True, exist_ok=True)
                    
                    # Copy file with metadata preservation
                    shutil.copy2(file_path, target_file)
                    
                    # Validate copy
                    if self._validate_file_copy(file_path, str(target_file)):
                        migration_results['migrated_files'].append(str(relative_path))
                    else:
                        migration_results['failed_files'].append(str(relative_path))
                        migration_results['warnings'].append(f"Validation failed for {relative_path}")
                    
                except Exception as e:
                    error_msg = f"Failed to migrate {file_path}: {e}"
                    self.logger.error(error_msg)
                    migration_results['failed_files'].append(file_path)
                    migration_results['warnings'].append(error_msg)
            
            # Copy critical non-Python files
            self._migrate_critical_files(migration_results)
            
            # Execute post-migration validation
            if self.config['validation_enabled']:
                validation_results = self._execute_validation_suite(migration_plan)
                migration_results['validation_results'] = validation_results
            
            migration_results['status'] = 'completed'
            migration_results['end_time'] = datetime.now().isoformat()
            
            self.logger.info("✅ Migration completed successfully")
            
        except Exception as e:
            error_msg = f"Migration failed: {e}"
            self.logger.error(error_msg)
            migration_results['status'] = 'failed'
            migration_results['error'] = error_msg
            migration_results['end_time'] = datetime.now().isoformat()
        
        # Save migration results
        self._save_migration_results(migration_results)
        
        return migration_results
    
    def _migrate_critical_files(self, migration_results: Dict):
        """Migrate critical non-Python files"""
        critical_files = [
            "AAI-GENERAL-ALMANAC.md",
            "brain/Claude.md",
            "brain/logs/queue.json",
            "brain/logs/openrouter_costs.json",
            "brain/standards/",
            "PRPs/neural-intelligence-amplification-system-v2.md",
            "ideas/idea_registry.md",
            "dashboards/status.md",
            "README.md",
            "requirements.txt"
        ]
        
        for critical_file in critical_files:
            try:
                source_path = self.source_path / critical_file
                if source_path.exists():
                    target_path = self.target_path / critical_file
                    
                    if source_path.is_dir():
                        shutil.copytree(source_path, target_path, dirs_exist_ok=True)
                    else:
                        target_path.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(source_path, target_path)
                    
                    migration_results['migrated_files'].append(critical_file)
                    self.logger.info(f"📄 Migrated critical file: {critical_file}")
                    
            except Exception as e:
                error_msg = f"Failed to migrate critical file {critical_file}: {e}"
                self.logger.warning(error_msg)
                migration_results['warnings'].append(error_msg)
    
    def _validate_file_copy(self, source_path: str, target_path: str) -> bool:
        """Validate file copy using checksums"""
        try:
            def file_checksum(filepath):
                hash_md5 = hashlib.md5()
                with open(filepath, "rb") as f:
                    for chunk in iter(lambda: f.read(4096), b""):
                        hash_md5.update(chunk)
                return hash_md5.hexdigest()
            
            source_checksum = file_checksum(source_path)
            target_checksum = file_checksum(target_path)
            
            return source_checksum == target_checksum
            
        except Exception as e:
            self.logger.warning(f"Checksum validation failed for {source_path}: {e}")
            return False
    
    def _execute_validation_suite(self, migration_plan: MigrationPlan) -> Dict:
        """Execute comprehensive post-migration validation"""
        validation_results = {
            'timestamp': datetime.now().isoformat(),
            'tests_passed': 0,
            'tests_failed': 0,
            'test_results': {}
        }
        
        # Test 1: File integrity check
        try:
            integrity_passed = self._validate_file_integrity()
            validation_results['test_results']['file_integrity'] = integrity_passed
            if integrity_passed:
                validation_results['tests_passed'] += 1
            else:
                validation_results['tests_failed'] += 1
        except Exception as e:
            validation_results['test_results']['file_integrity'] = False
            validation_results['tests_failed'] += 1
        
        # Test 2: Critical file presence
        try:
            critical_files_present = self._validate_critical_files_present()
            validation_results['test_results']['critical_files'] = critical_files_present
            if critical_files_present:
                validation_results['tests_passed'] += 1
            else:
                validation_results['tests_failed'] += 1
        except Exception as e:
            validation_results['test_results']['critical_files'] = False
            validation_results['tests_failed'] += 1
        
        # Test 3: Directory structure validation
        try:
            structure_valid = self._validate_directory_structure()
            validation_results['test_results']['directory_structure'] = structure_valid
            if structure_valid:
                validation_results['tests_passed'] += 1
            else:
                validation_results['tests_failed'] += 1
        except Exception as e:
            validation_results['test_results']['directory_structure'] = False
            validation_results['tests_failed'] += 1
        
        return validation_results
    
    def _validate_file_integrity(self) -> bool:
        """Validate that migrated files maintain integrity"""
        # Sample validation of key files
        key_files = [
            "brain/Claude.md",
            "AAI-GENERAL-ALMANAC.md",
            "brain/logs/queue.json"
        ]
        
        for file_path in key_files:
            source = self.source_path / file_path
            target = self.target_path / file_path
            
            if source.exists() and target.exists():
                if not self._validate_file_copy(str(source), str(target)):
                    self.logger.error(f"Integrity check failed for {file_path}")
                    return False
        
        return True
    
    def _validate_critical_files_present(self) -> bool:
        """Validate that all critical files are present"""
        critical_files = [
            "brain/Claude.md",
            "AAI-GENERAL-ALMANAC.md",
            "brain/logs/queue.json"
        ]
        
        for file_path in critical_files:
            target_file = self.target_path / file_path
            if not target_file.exists():
                self.logger.error(f"Critical file missing: {file_path}")
                return False
        
        return True
    
    def _validate_directory_structure(self) -> bool:
        """Validate that essential directory structure exists"""
        essential_dirs = [
            "brain",
            "brain/modules",
            "brain/logs",
            "PRPs",
            "ideas"
        ]
        
        for dir_path in essential_dirs:
            target_dir = self.target_path / dir_path
            if not target_dir.exists():
                self.logger.error(f"Essential directory missing: {dir_path}")
                return False
        
        return True
    
    def _save_migration_results(self, results: Dict):
        """Save migration results for future analysis"""
        results_path = self.target_path / "brain" / "logs" / "migration_results.json"
        results_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(results_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        self.logger.info(f"Migration results saved to: {results_path}")
    
    def recommend_migration_set(self) -> Dict:
        """AI-powered recommendation of optimal migration set"""
        self.logger.info("🤖 Generating AI migration recommendations...")
        
        # Analyze all modules
        module_scores = self.vitality_scorer.analyze_all_modules()
        
        # Generate predictions
        predictions = self.generate_migration_predictions(module_scores)
        
        # Create migration plan
        migration_plan = self.create_migration_plan(module_scores, predictions)
        
        # Generate recommendation report
        recommendation = {
            'generation_timestamp': datetime.now().isoformat(),
            'total_modules_analyzed': len(module_scores),
            'migration_plan': asdict(migration_plan),
            'ai_predictions': [asdict(p) for p in predictions],
            'recommendations': {
                'essential_modules': len(migration_plan.essential_modules),
                'high_priority_modules': len(migration_plan.high_priority_modules),
                'archive_candidates': len(migration_plan.archive_candidates),
                'estimated_duration_minutes': migration_plan.estimated_duration,
                'risk_level': 'LOW' if max(migration_plan.risk_assessment.values()) < 0.3 else 'MEDIUM'
            },
            'next_steps': [
                "Review and approve migration plan",
                "Execute prepare_migration_environment()",
                "Run execute_migration() with validated plan",
                "Perform post-migration validation",
                "Update system configurations for new path"
            ]
        }
        
        return recommendation

def main():
    """Main execution for AI Migration Assistant"""
    assistant = AIMigrationAssistant()
    
    print("🤖 AI-Managed Migration Assistant")
    print("=" * 50)
    
    # Generate recommendations
    recommendations = assistant.recommend_migration_set()
    
    print(f"📊 Analysis Results:")
    print(f"   Total Modules Analyzed: {recommendations['total_modules_analyzed']}")
    print(f"   Essential Modules: {recommendations['recommendations']['essential_modules']}")
    print(f"   High Priority Modules: {recommendations['recommendations']['high_priority_modules']}") 
    print(f"   Archive Candidates: {recommendations['recommendations']['archive_candidates']}")
    print(f"   Estimated Duration: {recommendations['recommendations']['estimated_duration_minutes']} minutes")
    print(f"   Risk Level: {recommendations['recommendations']['risk_level']}")
    
    # Save recommendations
    output_path = "ai_migration_recommendations.json"
    with open(output_path, 'w') as f:
        json.dump(recommendations, f, indent=2)
    
    print(f"📄 Recommendations saved to: {output_path}")
    
    return recommendations

if __name__ == "__main__":
    main()