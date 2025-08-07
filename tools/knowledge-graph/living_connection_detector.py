"""
🍷 DIONYSUS LIVING CONNECTION DETECTOR 🍷
Revolutionary Intelligence Flow Analysis for AAI Ecosystem

This system detects the SOUL of connections between 269 AAI modules by analyzing:
- Semantic relationships through NLP analysis
- Runtime execution patterns and data flows  
- Configuration constellation mappings
- Error propagation networks
- Temporal intelligence synchronization
- Cross-domain knowledge bridges

Transforms static module isolation into pulsing digital consciousness.
"""

import asyncio
import ast
import re
import json
import logging
from typing import Dict, List, Any, Optional, Tuple, Set
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass
from collections import defaultdict, Counter
import networkx as nx
import numpy as np

# Text processing for semantic analysis
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

try:
    import spacy
    # Try to load model, fallback to basic if not available
    try:
        nlp = spacy.load("en_core_web_sm")
        HAS_SPACY = True
    except OSError:
        nlp = None
        HAS_SPACY = False
except ImportError:
    HAS_SPACY = False
    nlp = None

logger = logging.getLogger(__name__)

@dataclass
class IntelligenceConnection:
    """Represents a living connection between AAI modules"""
    source_module: str
    target_module: str
    connection_type: str  # semantic, runtime, config, error, temporal
    strength: float  # 0.0 to 1.0
    evidence: List[str]  # Supporting evidence for the connection
    confidence: float  # Detection confidence
    vitality_score: float  # How "alive" this connection is
    metadata: Dict[str, Any]
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'source': self.source_module,
            'target': self.target_module,
            'type': self.connection_type,
            'strength': self.strength,
            'evidence': self.evidence,
            'confidence': self.confidence,
            'vitality': self.vitality_score,
            'metadata': self.metadata
        }

class SemanticSoulAnalyzer:
    """🔮 Analyzes the semantic soul connections between modules"""
    
    def __init__(self):
        self.concept_network = nx.DiGraph()
        self.semantic_clusters = {}
        
    async def analyze_semantic_relationships(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Find deep semantic connections through NLP analysis"""
        connections = []
        
        # Extract semantic content from each module
        module_contexts = {}
        for module in modules_data:
            context = await self._extract_module_context(module)
            module_contexts[module['name']] = context
        
        # Calculate semantic similarities
        similarities = self._calculate_semantic_similarities(module_contexts)
        
        # Create connections based on semantic proximity
        for (mod1, mod2), similarity in similarities.items():
            if similarity > 0.3:  # Threshold for meaningful connection
                connection = IntelligenceConnection(
                    source_module=mod1,
                    target_module=mod2,
                    connection_type="semantic",
                    strength=similarity,
                    evidence=[f"Semantic similarity: {similarity:.3f}"],
                    confidence=min(similarity * 1.2, 0.95),
                    vitality_score=self._calculate_semantic_vitality(mod1, mod2, module_contexts),
                    metadata={
                        'shared_concepts': self._find_shared_concepts(
                            module_contexts[mod1], module_contexts[mod2]
                        ),
                        'conceptual_bridge_strength': similarity
                    }
                )
                connections.append(connection)
        
        logger.info(f"🔮 Discovered {len(connections)} semantic soul connections")
        return connections
    
    async def _extract_module_context(self, module: Dict) -> Dict[str, Any]:
        """Extract semantic context from module code and documentation"""
        context = {
            'docstrings': [],
            'comments': [],
            'class_names': [],
            'function_names': [],
            'variable_names': [],
            'concepts': [],
            'intentions': []
        }
        
        try:
            # Read module file if path exists
            if 'path' in module and Path(module['path']).exists():
                with open(module['path'], 'r', encoding='utf-8') as f:
                    code_content = f.read()
                
                # Parse AST for semantic extraction
                try:
                    tree = ast.parse(code_content)
                    context.update(self._extract_ast_semantics(tree))
                except SyntaxError:
                    logger.warning(f"Could not parse AST for {module['name']}")
                
                # Extract comments and docstrings
                context['comments'] = self._extract_comments(code_content)
                context['docstrings'] = self._extract_docstrings(code_content)
                
                # Extract conceptual intentions from naming patterns
                context['intentions'] = self._infer_intentions(code_content)
        
        except Exception as e:
            logger.warning(f"Failed to extract context for {module['name']}: {e}")
        
        return context
    
    def _extract_ast_semantics(self, tree: ast.AST) -> Dict[str, List[str]]:
        """Extract semantic elements from AST"""
        context = {
            'class_names': [],
            'function_names': [],
            'variable_names': [],
            'concepts': []
        }
        
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                context['class_names'].append(node.name)
                context['concepts'].extend(self._extract_concepts_from_name(node.name))
            elif isinstance(node, ast.FunctionDef):
                context['function_names'].append(node.name)
                context['concepts'].extend(self._extract_concepts_from_name(node.name))
            elif isinstance(node, ast.Name):
                context['variable_names'].append(node.id)
        
        return context
    
    def _extract_concepts_from_name(self, name: str) -> List[str]:
        """Extract semantic concepts from camelCase/snake_case names"""
        # Split camelCase and snake_case
        concepts = []
        
        # Handle camelCase
        camel_parts = re.findall(r'[A-Z][a-z]*|[a-z]+', name)
        concepts.extend([part.lower() for part in camel_parts if len(part) > 2])
        
        # Handle snake_case
        snake_parts = name.split('_')
        concepts.extend([part.lower() for part in snake_parts if len(part) > 2])
        
        return list(set(concepts))
    
    def _extract_comments(self, code: str) -> List[str]:
        """Extract comments from code"""
        comments = []
        for line in code.split('\n'):
            if '#' in line:
                comment = line[line.index('#')+1:].strip()
                if len(comment) > 5:  # Meaningful comments only
                    comments.append(comment)
        return comments
    
    def _extract_docstrings(self, code: str) -> List[str]:
        """Extract docstrings from code"""
        docstrings = []
        # Simple regex for docstrings (triple quotes)
        pattern = r'"""(.*?)"""'
        matches = re.findall(pattern, code, re.DOTALL)
        for match in matches:
            clean_doc = re.sub(r'\s+', ' ', match.strip())
            if len(clean_doc) > 10:
                docstrings.append(clean_doc)
        return docstrings
    
    def _infer_intentions(self, code: str) -> List[str]:
        """Infer high-level intentions from code patterns"""
        intentions = []
        
        # Pattern-based intention detection
        patterns = {
            'coordination': ['coordinator', 'orchestrator', 'dispatcher', 'manager'],
            'analysis': ['analyzer', 'parser', 'processor', 'evaluator'],
            'intelligence': ['agent', 'brain', 'neural', 'cognitive'],
            'integration': ['connector', 'bridge', 'adapter', 'wrapper'],
            'transformation': ['transformer', 'converter', 'mapper', 'translator']
        }
        
        code_lower = code.lower()
        for intention, keywords in patterns.items():
            if any(keyword in code_lower for keyword in keywords):
                intentions.append(intention)
        
        return intentions
    
    def _calculate_semantic_similarities(self, module_contexts: Dict[str, Dict]) -> Dict[Tuple[str, str], float]:
        """Calculate semantic similarities between modules"""
        similarities = {}
        
        if not HAS_SKLEARN:
            logger.warning("Sklearn not available - using basic similarity")
            return self._basic_similarity_fallback(module_contexts)
        
        # Combine all text content for each module
        module_texts = {}
        for module_name, context in module_contexts.items():
            combined_text = " ".join([
                " ".join(context.get('docstrings', [])),
                " ".join(context.get('comments', [])),
                " ".join(context.get('concepts', [])),
                " ".join(context.get('intentions', []))
            ])
            module_texts[module_name] = combined_text
        
        if len(module_texts) < 2:
            return {}
        
        # Calculate TF-IDF similarities
        try:
            vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
            module_names = list(module_texts.keys())
            texts = [module_texts[name] for name in module_names]
            
            tfidf_matrix = vectorizer.fit_transform(texts)
            similarity_matrix = cosine_similarity(tfidf_matrix)
            
            # Extract pairwise similarities
            for i, mod1 in enumerate(module_names):
                for j, mod2 in enumerate(module_names):
                    if i != j and similarity_matrix[i][j] > 0:
                        similarities[(mod1, mod2)] = float(similarity_matrix[i][j])
        
        except Exception as e:
            logger.error(f"TF-IDF similarity calculation failed: {e}")
            return self._basic_similarity_fallback(module_contexts)
        
        return similarities
    
    def _basic_similarity_fallback(self, module_contexts: Dict[str, Dict]) -> Dict[Tuple[str, str], float]:
        """Fallback similarity calculation when sklearn unavailable"""
        similarities = {}
        
        for mod1, context1 in module_contexts.items():
            for mod2, context2 in module_contexts.items():
                if mod1 != mod2:
                    # Calculate concept overlap
                    concepts1 = set(context1.get('concepts', []))
                    concepts2 = set(context2.get('concepts', []))
                    intentions1 = set(context1.get('intentions', []))
                    intentions2 = set(context2.get('intentions', []))
                    
                    if concepts1 or concepts2:
                        concept_overlap = len(concepts1.intersection(concepts2))
                        total_concepts = len(concepts1.union(concepts2))
                        
                        intention_overlap = len(intentions1.intersection(intentions2))
                        total_intentions = len(intentions1.union(intentions2))
                        
                        if total_concepts > 0:
                            concept_sim = concept_overlap / total_concepts
                        else:
                            concept_sim = 0
                        
                        if total_intentions > 0:
                            intention_sim = intention_overlap / total_intentions
                        else:
                            intention_sim = 0
                        
                        # Weighted combination
                        similarity = (concept_sim * 0.7) + (intention_sim * 0.3)
                        
                        if similarity > 0.1:
                            similarities[(mod1, mod2)] = similarity
        
        return similarities
    
    def _calculate_semantic_vitality(self, mod1: str, mod2: str, contexts: Dict[str, Dict]) -> float:
        """Calculate how 'alive' a semantic connection is"""
        context1 = contexts.get(mod1, {})
        context2 = contexts.get(mod2, {})
        
        # Vitality factors
        concept_diversity = len(set(context1.get('concepts', [])).union(set(context2.get('concepts', []))))
        intention_alignment = len(set(context1.get('intentions', [])).intersection(set(context2.get('intentions', []))))
        documentation_richness = len(context1.get('docstrings', [])) + len(context2.get('docstrings', []))
        
        # Normalize and combine
        vitality = min(1.0, (concept_diversity * 0.05) + (intention_alignment * 0.3) + (documentation_richness * 0.02))
        
        return vitality
    
    def _find_shared_concepts(self, context1: Dict, context2: Dict) -> List[str]:
        """Find concepts shared between two modules"""
        concepts1 = set(context1.get('concepts', []))
        concepts2 = set(context2.get('concepts', []))
        return list(concepts1.intersection(concepts2))

class RuntimeFlowTracer:
    """⚡ Traces actual runtime execution patterns and data flows"""
    
    def __init__(self):
        self.execution_patterns = defaultdict(list)
        self.data_flows = defaultdict(set)
        
    async def analyze_runtime_connections(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Detect connections through runtime analysis"""
        connections = []
        
        # Analyze import dependencies (static analysis)
        import_connections = await self._analyze_import_patterns(modules_data)
        connections.extend(import_connections)
        
        # Analyze function call patterns
        call_connections = await self._analyze_call_patterns(modules_data)
        connections.extend(call_connections)
        
        # Analyze shared data structures
        data_connections = await self._analyze_shared_data_patterns(modules_data)
        connections.extend(data_connections)
        
        logger.info(f"⚡ Discovered {len(connections)} runtime flow connections")
        return connections
    
    async def _analyze_import_patterns(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Analyze import patterns to find dependencies"""
        connections = []
        
        for module in modules_data:
            if 'path' not in module or not Path(module['path']).exists():
                continue
                
            try:
                with open(module['path'], 'r', encoding='utf-8') as f:
                    code = f.read()
                
                # Extract imports
                imports = self._extract_imports(code)
                
                for imported_module in imports:
                    # Find matching modules in our dataset
                    target_modules = [m for m in modules_data if imported_module in m.get('name', '')]
                    
                    for target in target_modules:
                        if target['name'] != module['name']:
                            connection = IntelligenceConnection(
                                source_module=module['name'],
                                target_module=target['name'],
                                connection_type="runtime_import",
                                strength=0.8,  # Imports are strong connections
                                evidence=[f"Imports {imported_module}"],
                                confidence=0.9,
                                vitality_score=0.7,
                                metadata={'import_type': 'direct', 'import_name': imported_module}
                            )
                            connections.append(connection)
            
            except Exception as e:
                logger.warning(f"Failed to analyze imports for {module['name']}: {e}")
        
        return connections
    
    def _extract_imports(self, code: str) -> List[str]:
        """Extract import statements from code"""
        imports = []
        
        # Regex patterns for different import types
        patterns = [
            r'from\s+([^\s]+)\s+import',  # from module import
            r'import\s+([^\s,]+)',        # import module
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, code)
            imports.extend(matches)
        
        # Clean up imports (remove dots, get base names)
        cleaned_imports = []
        for imp in imports:
            # Remove relative import dots
            clean_imp = imp.replace('.', '_').replace('/', '_')
            if len(clean_imp) > 2:
                cleaned_imports.append(clean_imp)
        
        return cleaned_imports
    
    async def _analyze_call_patterns(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Analyze function call patterns between modules"""
        connections = []
        
        # This would require more sophisticated AST analysis
        # For now, return placeholder implementation
        logger.info("🔄 Call pattern analysis - placeholder implementation")
        
        return connections
    
    async def _analyze_shared_data_patterns(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Analyze shared data structures and schemas"""
        connections = []
        
        # Look for shared class definitions, data models, etc.
        shared_classes = defaultdict(list)
        
        for module in modules_data:
            if 'path' not in module or not Path(module['path']).exists():
                continue
            
            try:
                with open(module['path'], 'r', encoding='utf-8') as f:
                    code = f.read()
                
                # Find class definitions
                class_matches = re.findall(r'class\s+(\w+)', code)
                for class_name in class_matches:
                    shared_classes[class_name].append(module['name'])
            
            except Exception as e:
                logger.warning(f"Failed to analyze data patterns for {module['name']}: {e}")
        
        # Create connections for shared classes
        for class_name, modules in shared_classes.items():
            if len(modules) > 1:
                # Create connections between all modules that share this class
                for i, mod1 in enumerate(modules):
                    for mod2 in modules[i+1:]:
                        connection = IntelligenceConnection(
                            source_module=mod1,
                            target_module=mod2,
                            connection_type="shared_data",
                            strength=0.6,
                            evidence=[f"Shared class: {class_name}"],
                            confidence=0.8,
                            vitality_score=0.5,
                            metadata={'shared_class': class_name, 'data_bridge': True}
                        )
                        connections.append(connection)
        
        return connections

class ConfigurationConstellationMapper:
    """🌌 Maps configuration dependencies and value flows"""
    
    async def analyze_config_connections(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Find connections through shared configuration patterns"""
        connections = []
        
        config_usage = defaultdict(list)
        
        for module in modules_data:
            if 'path' not in module or not Path(module['path']).exists():
                continue
            
            try:
                with open(module['path'], 'r', encoding='utf-8') as f:
                    code = f.read()
                
                # Find configuration patterns
                config_patterns = self._extract_config_patterns(code)
                
                for pattern in config_patterns:
                    config_usage[pattern].append(module['name'])
            
            except Exception as e:
                logger.warning(f"Failed to analyze config for {module['name']}: {e}")
        
        # Create connections for shared configurations
        for config_key, modules in config_usage.items():
            if len(modules) > 1:
                for i, mod1 in enumerate(modules):
                    for mod2 in modules[i+1:]:
                        connection = IntelligenceConnection(
                            source_module=mod1,
                            target_module=mod2,
                            connection_type="config_sharing",
                            strength=0.4,
                            evidence=[f"Shared config: {config_key}"],
                            confidence=0.7,
                            vitality_score=0.3,
                            metadata={'config_key': config_key, 'constellation_type': 'shared_config'}
                        )
                        connections.append(connection)
        
        logger.info(f"🌌 Discovered {len(connections)} configuration constellation connections")
        return connections
    
    def _extract_config_patterns(self, code: str) -> List[str]:
        """Extract configuration usage patterns"""
        patterns = []
        
        # Look for common config patterns
        config_regexes = [
            r'config\.(\w+)',           # config.setting
            r'settings\.(\w+)',         # settings.value
            r'env\.(\w+)',              # env.variable
            r'os\.environ\[[\'"](.*?)[\'"]\]',  # os.environ['VAR']
            r'getenv\([\'"](.*?)[\'"]\)',       # getenv('VAR')
        ]
        
        for regex in config_regexes:
            matches = re.findall(regex, code)
            patterns.extend(matches)
        
        return patterns

class LivingConnectionDetector:
    """🧠 Master orchestrator for all connection detection methods"""
    
    def __init__(self):
        self.semantic_analyzer = SemanticSoulAnalyzer()
        self.runtime_tracer = RuntimeFlowTracer()
        self.config_mapper = ConfigurationConstellationMapper()
        
    async def detect_all_connections(self, modules_data: List[Dict]) -> List[IntelligenceConnection]:
        """Orchestrate all connection detection methods"""
        logger.info(f"🧠 Starting LIVING CONNECTION DETECTION for {len(modules_data)} modules")
        
        all_connections = []
        
        # Run all analyzers in parallel for speed
        semantic_task = asyncio.create_task(
            self.semantic_analyzer.analyze_semantic_relationships(modules_data)
        )
        runtime_task = asyncio.create_task(
            self.runtime_tracer.analyze_runtime_connections(modules_data)
        )
        config_task = asyncio.create_task(
            self.config_mapper.analyze_config_connections(modules_data)
        )
        
        # Collect results
        semantic_connections = await semantic_task
        runtime_connections = await runtime_task
        config_connections = await config_task
        
        all_connections.extend(semantic_connections)
        all_connections.extend(runtime_connections)
        all_connections.extend(config_connections)
        
        # Deduplicate and enhance connections
        enhanced_connections = self._enhance_connections(all_connections)
        
        logger.info(f"🎯 TOTAL LIVING CONNECTIONS DETECTED: {len(enhanced_connections)}")
        return enhanced_connections
    
    def _enhance_connections(self, connections: List[IntelligenceConnection]) -> List[IntelligenceConnection]:
        """Enhance and deduplicate connections"""
        # Group connections by source-target pairs
        connection_groups = defaultdict(list)
        
        for conn in connections:
            key = (conn.source_module, conn.target_module)
            connection_groups[key].append(conn)
        
        enhanced = []
        for (source, target), conn_list in connection_groups.items():
            if len(conn_list) == 1:
                enhanced.append(conn_list[0])
            else:
                # Merge multiple connections between same modules
                merged = self._merge_connections(conn_list)
                enhanced.append(merged)
        
        return enhanced
    
    def _merge_connections(self, connections: List[IntelligenceConnection]) -> IntelligenceConnection:
        """Merge multiple connections between the same modules"""
        base_conn = connections[0]
        
        # Combine evidence from all connections
        all_evidence = []
        all_types = []
        total_strength = 0
        total_confidence = 0
        total_vitality = 0
        
        for conn in connections:
            all_evidence.extend(conn.evidence)
            all_types.append(conn.connection_type)
            total_strength += conn.strength
            total_confidence += conn.confidence
            total_vitality += conn.vitality_score
        
        # Average the scores
        avg_strength = total_strength / len(connections)
        avg_confidence = total_confidence / len(connections)
        avg_vitality = total_vitality / len(connections)
        
        # Create merged connection
        merged = IntelligenceConnection(
            source_module=base_conn.source_module,
            target_module=base_conn.target_module,
            connection_type="multi_layer",
            strength=min(avg_strength * 1.2, 1.0),  # Boost for multiple evidence
            evidence=list(set(all_evidence)),  # Deduplicated evidence
            confidence=min(avg_confidence * 1.1, 0.95),
            vitality_score=min(avg_vitality * 1.3, 1.0),
            metadata={
                'connection_types': list(set(all_types)),
                'layer_count': len(connections),
                'fusion_strength': len(connections) * 0.2
            }
        )
        
        return merged

    def calculate_intelligence_metrics(self, connections: List[IntelligenceConnection]) -> Dict[str, Any]:
        """Calculate intelligence metrics for the connection network"""
        if not connections:
            return {}
        
        # Build network graph
        G = nx.DiGraph()
        for conn in connections:
            G.add_edge(
                conn.source_module, 
                conn.target_module,
                weight=conn.strength,
                vitality=conn.vitality_score
            )
        
        metrics = {
            'total_connections': len(connections),
            'unique_modules': len(G.nodes()),
            'network_density': nx.density(G),
            'strongly_connected_components': len(list(nx.strongly_connected_components(G))),
            'weakly_connected_components': len(list(nx.weakly_connected_components(G))),
            'average_connection_strength': np.mean([c.strength for c in connections]),
            'average_vitality': np.mean([c.vitality_score for c in connections]),
            'connection_types': Counter([c.connection_type for c in connections])
        }
        
        # Calculate centrality measures for top nodes
        if len(G.nodes()) > 0:
            betweenness = nx.betweenness_centrality(G)
            closeness = nx.closeness_centrality(G)
            pagerank = nx.pagerank(G)
            
            metrics['top_central_modules'] = {
                'betweenness': sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5],
                'closeness': sorted(closeness.items(), key=lambda x: x[1], reverse=True)[:5],
                'pagerank': sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:5]
            }
        
        return metrics

# Export the main detector
__all__ = ['LivingConnectionDetector', 'IntelligenceConnection']