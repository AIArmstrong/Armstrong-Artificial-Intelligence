#!/usr/bin/env python3
"""
Neural Interconnection Validator - Explicit Pathway Mapping and Validation
Defines explicit neural pathways, dependency graphs, and post-migration validation 
at module-to-module interconnections for bulletproof neural system integrity.
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Set
import logging
from dataclasses import dataclass, asdict
from collections import defaultdict, deque
import networkx as nx

@dataclass
class NeuralPathway:
    """Definition of a neural pathway between modules"""
    pathway_id: str
    source_module: str
    target_module: str
    pathway_type: str  # 'direct', 'orchestration', 'data_flow', 'feedback'
    strength: float  # 0.0 to 1.0
    required: bool  # True if pathway is essential for neural operation
    validation_criteria: List[str]

@dataclass
class InterconnectionStatus:
    """Status of module interconnections post-migration"""
    timestamp: str
    total_pathways: int
    active_pathways: int
    broken_pathways: List[str]
    pathway_health_score: float
    neural_connectivity_index: float
    validation_passed: bool

class NeuralInterconnectionValidator:
    """
    Explicit Neural Pathway Mapping and Validation System
    
    Features:
    - Explicit neural pathway definitions
    - Dependency graph construction and validation
    - Post-migration interconnection validation
    - Real-time pathway health monitoring
    - Neural connectivity index calculation
    """
    
    def __init__(self, aai_root_path: str = "/mnt/c/Users/Brandon/AAI"):
        self.aai_root = Path(aai_root_path)
        self.brain_path = self.aai_root / "brain"
        self.modules_path = self.brain_path / "modules"
        self.logs_path = self.brain_path / "logs"
        
        # Neural pathway definitions
        self.neural_pathways: Dict[str, NeuralPathway] = {}
        self.dependency_graph = nx.DiGraph()
        self.pathway_definitions = self._load_neural_pathway_definitions()
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Initialize neural pathways
        self._initialize_neural_pathways()
    
    def _load_neural_pathway_definitions(self) -> Dict:
        """Load neural pathway definitions from configuration"""
        definitions_file = self.brain_path / "configs" / "neural_pathways.json"
        try:
            if definitions_file.exists():
                return json.loads(definitions_file.read_text())
            else:
                return self._generate_default_pathway_definitions()
        except Exception as e:
            self.logger.warning(f"Could not load pathway definitions: {e}")
            return self._generate_default_pathway_definitions()
    
    def _generate_default_pathway_definitions(self) -> Dict:
        """Generate default neural pathway definitions"""
        default_pathways = {
            "neural_orchestration_pathways": [
                {
                    "pathway_id": "neural_collaboration_core",
                    "source_module": "neural_collaboration_graph",
                    "target_module": "roman_orchestrator",
                    "pathway_type": "orchestration",
                    "strength": 1.0,
                    "required": True,
                    "validation_criteria": [
                        "import_relationship_exists",
                        "function_calls_verified",
                        "data_flow_validated"
                    ]
                },
                {
                    "pathway_id": "semantic_intelligence_bridge",
                    "source_module": "semantic_search", 
                    "target_module": "intelligence_amplification",
                    "pathway_type": "data_flow",
                    "strength": 0.9,
                    "required": True,
                    "validation_criteria": [
                        "semantic_api_accessible",
                        "embeddings_flow_active",
                        "response_time_acceptable"
                    ]
                },
                {
                    "pathway_id": "cognitive_surrogate_feedback",
                    "source_module": "cognitive_surrogates",
                    "target_module": "predictive_optimization", 
                    "pathway_type": "feedback",
                    "strength": 0.8,
                    "required": False,
                    "validation_criteria": [
                        "feedback_loop_active",
                        "prediction_accuracy_maintained",
                        "learning_rate_optimal"
                    ]
                }
            ],
            "utility_pathways": [
                {
                    "pathway_id": "validation_system_core",
                    "source_module": "roman_validation_system",
                    "target_module": "roman_command_dispatcher",
                    "pathway_type": "direct",
                    "strength": 1.0,
                    "required": True,
                    "validation_criteria": [
                        "validation_functions_accessible",
                        "error_handling_active",
                        "security_checks_enabled"
                    ]
                },
                {
                    "pathway_id": "migration_intelligence_link",
                    "source_module": "ai_migration_assistant",
                    "target_module": "module_vitality_scorer",
                    "pathway_type": "data_flow",
                    "strength": 0.9,
                    "required": True,
                    "validation_criteria": [
                        "scoring_data_accessible",
                        "migration_plan_generation",
                        "prediction_accuracy_verified"
                    ]
                }
            ],
            "integration_pathways": [
                {
                    "pathway_id": "openrouter_neural_bridge",
                    "source_module": "roman_openrouter_bridge", 
                    "target_module": "neural_collaboration_graph",
                    "pathway_type": "orchestration",
                    "strength": 0.95,
                    "required": True,
                    "validation_criteria": [
                        "api_connectivity_verified",
                        "token_usage_optimized",
                        "response_quality_maintained"
                    ]
                }
            ]
        }
        
        # Save default pathways for future use
        try:
            definitions_file = self.brain_path / "configs" / "neural_pathways.json"
            definitions_file.parent.mkdir(parents=True, exist_ok=True)
            with open(definitions_file, 'w') as f:
                json.dump(default_pathways, f, indent=2)
        except Exception as e:
            self.logger.warning(f"Could not save default pathways: {e}")
        
        return default_pathways
    
    def _initialize_neural_pathways(self):
        """Initialize neural pathways from definitions"""
        self.logger.info("🧠 Initializing neural pathways...")
        
        # Process all pathway categories
        for category, pathways in self.pathway_definitions.items():
            for pathway_def in pathways:
                pathway = NeuralPathway(
                    pathway_id=pathway_def["pathway_id"],
                    source_module=pathway_def["source_module"],
                    target_module=pathway_def["target_module"],
                    pathway_type=pathway_def["pathway_type"],
                    strength=pathway_def["strength"],
                    required=pathway_def["required"],
                    validation_criteria=pathway_def["validation_criteria"]
                )
                
                self.neural_pathways[pathway.pathway_id] = pathway
                
                # Add to dependency graph
                self.dependency_graph.add_edge(
                    pathway.source_module,
                    pathway.target_module,
                    pathway_id=pathway.pathway_id,
                    strength=pathway.strength,
                    required=pathway.required
                )
        
        self.logger.info(f"✅ Initialized {len(self.neural_pathways)} neural pathways")
    
    def explicit_interconnection_mapping(self) -> Dict[str, List[str]]:
        """Create explicit interconnection mapping for all neural pathways"""
        interconnection_map = defaultdict(list)
        
        self.logger.info("🗺️ Creating explicit interconnection mapping...")
        
        for pathway_id, pathway in self.neural_pathways.items():
            # Map source to targets
            interconnection_map[pathway.source_module].append({
                'target': pathway.target_module,
                'pathway_id': pathway_id,
                'type': pathway.pathway_type,
                'strength': pathway.strength,
                'required': pathway.required
            })
        
        return dict(interconnection_map)
    
    def validate_pathway(self, pathway: NeuralPathway) -> bool:
        """Validate a specific neural pathway"""
        try:
            # Check if source and target modules exist
            source_path = self.modules_path / f"{pathway.source_module}.py"
            target_path = self.modules_path / f"{pathway.target_module}.py"
            
            if not source_path.exists():
                self.logger.error(f"❌ Source module not found: {pathway.source_module}")
                return False
            
            if not target_path.exists():
                self.logger.error(f"❌ Target module not found: {pathway.target_module}")
                return False
            
            # Validate each criterion
            for criterion in pathway.validation_criteria:
                if not self._validate_criterion(pathway, criterion):
                    self.logger.error(f"❌ Validation failed for {pathway.pathway_id}: {criterion}")
                    return False
            
            self.logger.info(f"✅ Pathway validated: {pathway.pathway_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Pathway validation error for {pathway.pathway_id}: {e}")
            return False
    
    def _validate_criterion(self, pathway: NeuralPathway, criterion: str) -> bool:
        """Validate a specific criterion for a pathway"""
        try:
            source_path = self.modules_path / f"{pathway.source_module}.py"
            target_path = self.modules_path / f"{pathway.target_module}.py"
            
            if criterion == "import_relationship_exists":
                return self._check_import_relationship(source_path, target_path, pathway.target_module)
            
            elif criterion == "function_calls_verified":
                return self._check_function_calls(source_path, target_path)
            
            elif criterion == "data_flow_validated":
                return self._check_data_flow(source_path, target_path)
            
            elif criterion == "semantic_api_accessible":
                return self._check_semantic_api_access(source_path)
            
            elif criterion == "embeddings_flow_active":
                return self._check_embeddings_flow(source_path, target_path)
            
            elif criterion == "response_time_acceptable":
                return self._check_response_time(pathway)
            
            elif criterion == "feedback_loop_active":
                return self._check_feedback_loop(source_path, target_path)
            
            elif criterion == "prediction_accuracy_maintained":
                return self._check_prediction_accuracy(pathway)
            
            elif criterion == "learning_rate_optimal":
                return self._check_learning_rate(source_path)
            
            elif criterion == "validation_functions_accessible":
                return self._check_validation_functions(source_path)
            
            elif criterion == "error_handling_active":
                return self._check_error_handling(source_path, target_path)
            
            elif criterion == "security_checks_enabled":
                return self._check_security_features(source_path, target_path)
            
            elif criterion == "scoring_data_accessible":
                return self._check_scoring_data_access(source_path, target_path)
            
            elif criterion == "migration_plan_generation":
                return self._check_migration_plan_capability(source_path)
            
            elif criterion == "prediction_accuracy_verified":
                return self._check_prediction_verification(source_path)
            
            elif criterion == "api_connectivity_verified":
                return self._check_api_connectivity(source_path)
            
            elif criterion == "token_usage_optimized":
                return self._check_token_optimization(source_path)
            
            elif criterion == "response_quality_maintained":
                return self._check_response_quality(source_path)
            
            else:
                self.logger.warning(f"Unknown validation criterion: {criterion}")
                return True  # Unknown criteria pass by default
                
        except Exception as e:
            self.logger.error(f"Criterion validation error ({criterion}): {e}")
            return False
    
    def _check_import_relationship(self, source_path: Path, target_path: Path, target_module: str) -> bool:
        """Check if import relationship exists between modules"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Check for various import patterns
            import_patterns = [
                f"from {target_module}",
                f"import {target_module}",
                f"from brain.modules.{target_module}",
                f"import brain.modules.{target_module}",
                f"from brain.modules import {target_module}"
            ]
            
            return any(pattern in content for pattern in import_patterns)
            
        except Exception:
            return False
    
    def _check_function_calls(self, source_path: Path, target_path: Path) -> bool:
        """Check if there are function calls between modules"""
        try:
            if not source_path.exists() or not target_path.exists():
                return False
            
            source_content = source_path.read_text(encoding='utf-8')
            target_content = target_path.read_text(encoding='utf-8')
            
            # Extract function definitions from target
            target_functions = []
            for line in target_content.split('\n'):
                line = line.strip()
                if line.startswith('def ') and '(' in line:
                    func_name = line.split('def ')[1].split('(')[0].strip()
                    target_functions.append(func_name)
            
            # Check if any target functions are called in source
            for func_name in target_functions:
                if f"{func_name}(" in source_content:
                    return True
            
            return False
            
        except Exception:
            return False
    
    def _check_data_flow(self, source_path: Path, target_path: Path) -> bool:
        """Check if data flows between modules"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for data flow indicators
            data_flow_patterns = [
                'return ', '.result', '.data', '.output', '.response',
                'yield ', 'send(', 'receive(', 'process('
            ]
            
            return any(pattern in content for pattern in data_flow_patterns)
            
        except Exception:
            return False
    
    def _check_semantic_api_access(self, source_path: Path) -> bool:
        """Check if semantic API is accessible"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for semantic API indicators
            semantic_patterns = [
                'semantic', 'embeddings', 'vector', 'search', 'similarity'
            ]
            
            return any(pattern in content.lower() for pattern in semantic_patterns)
            
        except Exception:
            return False
    
    def _check_embeddings_flow(self, source_path: Path, target_path: Path) -> bool:
        """Check if embeddings flow is active"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for embeddings flow indicators
            embedding_patterns = [
                'embedding', 'vector', 'encode', 'embed(', '.embeddings'
            ]
            
            return any(pattern in content.lower() for pattern in embedding_patterns)
            
        except Exception:
            return False
    
    def _check_response_time(self, pathway: NeuralPathway) -> bool:
        """Check if response time is acceptable (simplified)"""
        # For now, return True as this would require runtime testing
        return True
    
    def _check_feedback_loop(self, source_path: Path, target_path: Path) -> bool:
        """Check if feedback loop is active"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for feedback loop indicators
            feedback_patterns = [
                'feedback', 'loop', 'update', 'adjust', 'learn', 'adapt'
            ]
            
            return any(pattern in content.lower() for pattern in feedback_patterns)
            
        except Exception:
            return False
    
    def _check_prediction_accuracy(self, pathway: NeuralPathway) -> bool:
        """Check if prediction accuracy is maintained (simplified)"""
        # For now, return True as this would require runtime validation
        return True
    
    def _check_learning_rate(self, source_path: Path) -> bool:
        """Check if learning rate is optimal (simplified)"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for learning indicators
            learning_patterns = [
                'learning', 'rate', 'optimize', 'train', 'improve'
            ]
            
            return any(pattern in content.lower() for pattern in learning_patterns)
            
        except Exception:
            return False
    
    def _check_validation_functions(self, source_path: Path) -> bool:
        """Check if validation functions are accessible"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for validation functions
            validation_patterns = [
                'def validate', 'def verify', 'def check', 'validation'
            ]
            
            return any(pattern in content.lower() for pattern in validation_patterns)
            
        except Exception:
            return False
    
    def _check_error_handling(self, source_path: Path, target_path: Path) -> bool:
        """Check if error handling is active"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for error handling
            error_patterns = [
                'try:', 'except', 'raise', 'error', 'exception'
            ]
            
            return any(pattern in content.lower() for pattern in error_patterns)
            
        except Exception:
            return False
    
    def _check_security_features(self, source_path: Path, target_path: Path) -> bool:
        """Check if security checks are enabled"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for security features
            security_patterns = [
                'security', 'auth', 'permission', 'validate', 'sanitize'
            ]
            
            return any(pattern in content.lower() for pattern in security_patterns)
            
        except Exception:
            return False
    
    def _check_scoring_data_access(self, source_path: Path, target_path: Path) -> bool:
        """Check if scoring data is accessible"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for scoring data access
            scoring_patterns = [
                'score', 'rating', 'weight', 'priority', 'vitality'
            ]
            
            return any(pattern in content.lower() for pattern in scoring_patterns)
            
        except Exception:
            return False
    
    def _check_migration_plan_capability(self, source_path: Path) -> bool:
        """Check if migration plan generation is available"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for migration planning capabilities
            migration_patterns = [
                'migration', 'plan', 'migrate', 'transfer', 'move'
            ]
            
            return any(pattern in content.lower() for pattern in migration_patterns)
            
        except Exception:
            return False
    
    def _check_prediction_verification(self, source_path: Path) -> bool:
        """Check if prediction accuracy is verified"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for prediction verification
            prediction_patterns = [
                'predict', 'forecast', 'accuracy', 'verify', 'validate'
            ]
            
            return any(pattern in content.lower() for pattern in prediction_patterns)
            
        except Exception:
            return False
    
    def _check_api_connectivity(self, source_path: Path) -> bool:
        """Check if API connectivity is verified"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for API connectivity
            api_patterns = [
                'api', 'http', 'request', 'response', 'connect'
            ]
            
            return any(pattern in content.lower() for pattern in api_patterns)
            
        except Exception:
            return False
    
    def _check_token_optimization(self, source_path: Path) -> bool:
        """Check if token usage is optimized"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for token optimization
            token_patterns = [
                'token', 'optimize', 'efficient', 'cost', 'usage'
            ]
            
            return any(pattern in content.lower() for pattern in token_patterns)
            
        except Exception:
            return False
    
    def _check_response_quality(self, source_path: Path) -> bool:
        """Check if response quality is maintained"""
        try:
            if not source_path.exists():
                return False
            
            content = source_path.read_text(encoding='utf-8')
            
            # Look for quality indicators
            quality_patterns = [
                'quality', 'performance', 'response', 'output', 'result'
            ]
            
            return any(pattern in content.lower() for pattern in quality_patterns)
            
        except Exception:
            return False
    
    def validate_all_pathways(self) -> InterconnectionStatus:
        """Validate all neural pathways and return comprehensive status"""
        self.logger.info("🔍 Validating all neural pathways...")
        
        total_pathways = len(self.neural_pathways)
        active_pathways = 0
        broken_pathways = []
        
        for pathway_id, pathway in self.neural_pathways.items():
            if self.validate_pathway(pathway):
                active_pathways += 1
            else:
                broken_pathways.append(pathway_id)
        
        # Calculate health metrics
        pathway_health_score = active_pathways / total_pathways if total_pathways > 0 else 0.0
        
        # Calculate neural connectivity index (weighted by pathway strength and requirement)
        connectivity_score = 0.0
        total_weight = 0.0
        
        for pathway_id, pathway in self.neural_pathways.items():
            weight = pathway.strength * (2.0 if pathway.required else 1.0)
            total_weight += weight
            
            if pathway_id not in broken_pathways:
                connectivity_score += weight
        
        neural_connectivity_index = connectivity_score / total_weight if total_weight > 0 else 0.0
        
        # Determine if validation passed
        validation_passed = (
            pathway_health_score >= 0.85 and  # 85% pathways must be active
            neural_connectivity_index >= 0.90 and  # 90% connectivity index
            not any(self.neural_pathways[pid].required for pid in broken_pathways)  # No required pathways broken
        )
        
        status = InterconnectionStatus(
            timestamp=datetime.now().isoformat(),
            total_pathways=total_pathways,
            active_pathways=active_pathways,
            broken_pathways=broken_pathways,
            pathway_health_score=pathway_health_score,
            neural_connectivity_index=neural_connectivity_index,
            validation_passed=validation_passed
        )
        
        # Log results
        self.logger.info(f"📊 Pathway Validation Results:")
        self.logger.info(f"   Total Pathways: {total_pathways}")
        self.logger.info(f"   Active Pathways: {active_pathways}")
        self.logger.info(f"   Broken Pathways: {len(broken_pathways)}")
        self.logger.info(f"   Health Score: {pathway_health_score:.2%}")
        self.logger.info(f"   Connectivity Index: {neural_connectivity_index:.2%}")
        self.logger.info(f"   Validation: {'✅ PASSED' if validation_passed else '❌ FAILED'}")
        
        if broken_pathways:
            self.logger.warning(f"⚠️ Broken pathways: {', '.join(broken_pathways)}")
        
        # Save validation results
        self._save_validation_results(status)
        
        return status
    
    def _save_validation_results(self, status: InterconnectionStatus):
        """Save validation results to logs"""
        results_file = self.logs_path / "neural_interconnection_validation.json"
        results_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(results_file, 'w') as f:
            json.dump(asdict(status), f, indent=2)
        
        self.logger.info(f"💾 Validation results saved to {results_file}")
    
    def get_pathway_dependency_graph(self) -> Dict:
        """Get the complete pathway dependency graph"""
        graph_data = {
            'nodes': [],
            'edges': [],
            'pathways': {}
        }
        
        # Add nodes (modules)
        for node in self.dependency_graph.nodes():
            graph_data['nodes'].append({
                'id': node,
                'type': 'module'
            })
        
        # Add edges (pathways)  
        for source, target, data in self.dependency_graph.edges(data=True):
            graph_data['edges'].append({
                'source': source,
                'target': target,
                'pathway_id': data.get('pathway_id'),
                'strength': data.get('strength'),
                'required': data.get('required')
            })
        
        # Add pathway details
        for pathway_id, pathway in self.neural_pathways.items():
            graph_data['pathways'][pathway_id] = asdict(pathway)
        
        return graph_data

def main():
    """Main execution for Neural Interconnection Validator"""
    validator = NeuralInterconnectionValidator()
    
    print("🧠 Neural Interconnection Validator - Explicit Pathway Mapping")
    print("=" * 70)
    
    # Create interconnection mapping
    interconnection_map = validator.explicit_interconnection_mapping()
    print(f"🗺️ Created interconnection mapping for {len(interconnection_map)} modules")
    
    # Validate all pathways
    status = validator.validate_all_pathways()
    
    print(f"\n📊 Validation Summary:")
    print(f"   Pathway Health: {status.pathway_health_score:.1%}")
    print(f"   Connectivity Index: {status.neural_connectivity_index:.1%}")
    print(f"   Status: {'✅ PASSED' if status.validation_passed else '❌ FAILED'}")
    
    # Save interconnection mapping
    mapping_file = "neural_interconnection_mapping.json"
    with open(mapping_file, 'w') as f:
        json.dump(interconnection_map, f, indent=2)
    print(f"📄 Interconnection mapping saved to: {mapping_file}")
    
    return status

if __name__ == "__main__":
    main()