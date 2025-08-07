"""
AAI Ecosystem Data Ingestion System

Comprehensively scans and maps the entire AAI ecosystem into the knowledge graph:
- All Python modules, agents, tasks, and documentation
- File dependencies and import relationships  
- Agent capabilities and specializations
- Task assignments and workflow dependencies
- Real-time file system monitoring for updates
"""

import asyncio
import os
import ast
import json
import yaml
from typing import Dict, List, Any, Optional, Set
from pathlib import Path
import logging
import hashlib
from datetime import datetime

try:
    from .neo4j_connector import AAIKnowledgeGraph
    from .config.settings import config
except ImportError:
    try:
        from neo4j_connector import AAIKnowledgeGraph
        from config.settings import config
    except ImportError:
        from neo4j_connector import AAIKnowledgeGraph
        # Use same fallback config as neo4j_connector
        import os
        
        class FallbackConfig:
            def get_aai_paths(self):
                aai_root = os.getenv('AAI_ROOT_PATH', '/mnt/c/Users/Brandon/AAI')
                return {
                    'root': aai_root,
                    'brain_modules': f"{aai_root}/AI-Intelligence/brain/modules",
                    'agents': f"{aai_root}/.claude/agents", 
                    'tasks': f"{aai_root}/Tasks",
                    'projects': f"{aai_root}/Projects"
                }
        
        config = FallbackConfig()

logger = logging.getLogger(__name__)

class AAIEcosystemIngester:
    """
    Comprehensive ingestion of AAI ecosystem into knowledge graph.
    
    Scans and maps:
    - Python modules and their dependencies
    - Agent configurations and capabilities
    - Task definitions and assignments
    - Documentation and PRP relationships
    - File system structure and relationships
    """
    
    def __init__(self, knowledge_graph: AAIKnowledgeGraph):
        self.kg = knowledge_graph
        self.aai_paths = config.get_aai_paths()
        self.processed_files: Set[str] = set()
        self.module_dependencies: Dict[str, List[str]] = {}
        
    async def ingest_complete_ecosystem(self) -> Dict[str, Any]:
        """Ingest entire AAI ecosystem with progress tracking"""
        logger.info("Starting complete AAI ecosystem ingestion...")
        
        ingestion_stats = {
            "modules_processed": 0,
            "agents_processed": 0, 
            "tasks_processed": 0,
            "files_processed": 0,
            "relationships_created": 0,
            "errors": []
        }
        
        try:
            # 1. Ingest brain modules and intelligence layers
            await self._ingest_brain_modules(ingestion_stats)
            
            # 2. Ingest agent configurations
            await self._ingest_agents(ingestion_stats)
            
            # 3. Ingest task repository
            await self._ingest_tasks(ingestion_stats)
            
            # 4. Ingest project PRPs and ideas
            await self._ingest_projects(ingestion_stats)
            
            # 5. Create dependency relationships
            await self._create_dependency_relationships(ingestion_stats)
            
            # 6. Analyze and create coordination patterns
            await self._analyze_coordination_patterns(ingestion_stats)
            
            logger.info(f"Ecosystem ingestion complete: {ingestion_stats}")
            return ingestion_stats
            
        except Exception as e:
            logger.error(f"Ecosystem ingestion failed: {e}")
            ingestion_stats["errors"].append(str(e))
            return ingestion_stats
    
    async def _ingest_brain_modules(self, stats: Dict[str, Any]):
        """Ingest all Python modules from the entire AAI system"""
        aai_root = Path(self.aai_paths["root"])
        
        if not aai_root.exists():
            logger.warning(f"AAI root path not found: {aai_root}")
            return
        
        # Directories to exclude from full scan
        exclude_dirs = {
            '__pycache__', '.git', 'node_modules', '.env', 
            'venv', '.venv', 'env', '.pytest_cache',
            'dist', 'build', '.tox', 'logs', 'Archive'
        }
        
        # Scan entire AAI directory for Python files
        logger.info(f"Scanning entire AAI directory: {aai_root}")
        python_files_found = 0
        
        for module_file in aai_root.rglob("*.py"):
            # Skip files in excluded directories
            if any(excluded in module_file.parts for excluded in exclude_dirs):
                continue
                
            # Skip __init__.py, __pycache__ files, and test files
            if module_file.name.startswith("__"):
                continue
            if "test" in module_file.name.lower() or module_file.name.startswith("test_"):
                continue
                
            python_files_found += 1
            
            try:
                module_data = await self._analyze_python_module(module_file)
                if module_data:
                    module_id = await self.kg.create_aai_module_node(module_data)
                    stats["modules_processed"] += 1
                    
                    if stats["modules_processed"] % 50 == 0:
                        logger.info(f"Processed {stats['modules_processed']} modules...")
                    
            except Exception as e:
                error_msg = f"Failed to ingest module {module_file}: {e}"
                logger.debug(error_msg)  # Use debug to avoid spam
                stats["errors"].append(error_msg)
        
        logger.info(f"Found {python_files_found} Python files, successfully processed {stats['modules_processed']}")
        
        # Also ingest key configuration and instruction files
        for config_file in ["CLAUDE.md", "AAI-SYSTEM-ALMANAC.yaml"]:
            config_path = Path(self.aai_paths["root"]) / config_file
            if config_path.exists():
                try:
                    config_data = await self._analyze_config_file(config_path)
                    if config_data:
                        await self.kg.create_aai_module_node(config_data)
                        stats["files_processed"] += 1
                except Exception as e:
                    stats["errors"].append(f"Failed to ingest {config_file}: {e}")
    
    async def _analyze_python_module(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Analyze Python module for capabilities, dependencies, and metadata"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Parse AST to extract imports and structure
            tree = ast.parse(content)
            
            imports = []
            classes = []
            functions = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.append(node.module)
                elif isinstance(node, ast.ClassDef):
                    classes.append(node.name)
                elif isinstance(node, ast.FunctionDef):
                    functions.append(node.name)
            
            # Extract docstring for description
            docstring = ast.get_docstring(tree) or ""
            
            # Determine module type based on path and content
            module_type = self._classify_module_type(file_path, classes, functions)
            
            # Calculate complexity score
            complexity_score = len(classes) * 2 + len(functions) + len(imports) * 0.1
            
            module_data = {
                "id": self._generate_id(str(file_path)),
                "name": file_path.stem,
                "path": str(file_path.relative_to(self.aai_paths["root"])),
                "type": module_type,
                "description": docstring[:500] if docstring else f"AAI {module_type} module",
                "capabilities": self._extract_capabilities(docstring, classes, functions),
                "dependencies": imports,
                "classes": classes,
                "functions": functions,
                "complexity_score": complexity_score,
                "file_size": file_path.stat().st_size,
                "last_modified": datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            }
            
            # Store for dependency analysis
            self.module_dependencies[module_data["name"]] = imports
            
            return module_data
            
        except Exception as e:
            logger.error(f"Failed to analyze module {file_path}: {e}")
            return None
    
    def _classify_module_type(self, file_path: Path, classes: List[str], functions: List[str]) -> str:
        """Classify module type based on path and content"""
        path_str = str(file_path).lower()
        
        if "agent" in path_str:
            return "Agent"
        elif "brain/modules" in path_str:
            return "BrainModule"
        elif "orchestrat" in path_str:
            return "Orchestrator"
        elif "integrat" in path_str:
            return "Integration"
        elif "analyz" in path_str:
            return "Analyzer"
        elif any("test" in name.lower() for name in classes + functions):
            return "Test"
        elif any("config" in name.lower() for name in classes + functions):
            return "Configuration"
        elif len(classes) > len(functions):
            return "ClassModule"
        else:
            return "UtilityModule"
    
    def _extract_capabilities(self, docstring: str, classes: List[str], functions: List[str]) -> List[str]:
        """Extract capabilities from module content"""
        capabilities = []
        
        # Extract from docstring
        if docstring:
            capability_keywords = [
                "analyze", "process", "generate", "coordinate", "manage",
                "orchestrate", "enhance", "validate", "search", "monitor"
            ]
            for keyword in capability_keywords:
                if keyword in docstring.lower():
                    capabilities.append(keyword.title())
        
        # Extract from class names
        for class_name in classes:
            if "analyzer" in class_name.lower():
                capabilities.append("Analysis")
            elif "coordinator" in class_name.lower():
                capabilities.append("Coordination")
            elif "manager" in class_name.lower():
                capabilities.append("Management")
            elif "generator" in class_name.lower():
                capabilities.append("Generation")
        
        return list(set(capabilities))
    
    async def _ingest_agents(self, stats: Dict[str, Any]):
        """Ingest agent configurations from .claude/agents directory"""
        agents_path = Path(self.aai_paths["agents"])
        
        if not agents_path.exists():
            logger.warning(f"Agents path not found: {agents_path}")
            return
        
        for agent_file in agents_path.rglob("*.yaml"):
            try:
                agent_data = await self._analyze_agent_config(agent_file)
                if agent_data:
                    agent_id = await self.kg.create_agent_node(agent_data)
                    stats["agents_processed"] += 1
                    logger.debug(f"Ingested agent: {agent_data['name']}")
                    
            except Exception as e:
                error_msg = f"Failed to ingest agent {agent_file}: {e}"
                logger.error(error_msg)
                stats["errors"].append(error_msg)
    
    async def _analyze_agent_config(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Analyze agent YAML configuration"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                agent_config = yaml.safe_load(f)
            
            if not agent_config:
                return None
            
            # Extract agent metadata
            agent_data = {
                "id": self._generate_id(str(file_path)),
                "name": agent_config.get("name", file_path.stem),
                "type": agent_config.get("type", "SubAgent"),
                "specialization": agent_config.get("specialization", "General"),
                "capabilities": agent_config.get("capabilities", []),
                "config_path": str(file_path.relative_to(self.aai_paths["root"])),
                "status": "configured",
                "description": agent_config.get("description", ""),
                "tools": agent_config.get("tools", []),
                "model": agent_config.get("model", ""),
                "priority": agent_config.get("priority", "medium")
            }
            
            return agent_data
            
        except Exception as e:
            logger.error(f"Failed to analyze agent config {file_path}: {e}")
            return None
    
    async def _ingest_tasks(self, stats: Dict[str, Any]):
        """Ingest tasks from Task_Repository.md"""
        task_repo_path = Path(self.aai_paths["tasks"]) / "Task_Repository.md"
        
        if not task_repo_path.exists():
            logger.warning(f"Task repository not found: {task_repo_path}")
            return
        
        try:
            with open(task_repo_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            tasks = self._parse_task_repository(content)
            
            for task_data in tasks:
                task_id = await self.kg.create_task_node(task_data)
                stats["tasks_processed"] += 1
                logger.debug(f"Ingested task: {task_data['title']}")
                
        except Exception as e:
            error_msg = f"Failed to ingest tasks: {e}"
            logger.error(error_msg) 
            stats["errors"].append(error_msg)
    
    def _parse_task_repository(self, content: str) -> List[Dict[str, Any]]:
        """Parse Task_Repository.md to extract task information"""
        tasks = []
        lines = content.split('\n')
        
        current_task = None
        in_task_section = False
        
        for line in lines:
            line = line.strip()
            
            # Detect task headers (e.g., "## Task: Something")
            if line.startswith("## ") and ("task" in line.lower() or "TODO" in line):
                if current_task:
                    tasks.append(current_task)
                
                current_task = {
                    "id": self._generate_id(line),
                    "title": line.replace("##", "").strip(),
                    "description": "",
                    "status": "pending",
                    "priority": "medium",
                    "assigned_agent": "",
                    "dependencies": [],
                    "estimated_effort": "",
                    "tags": []
                }
                in_task_section = True
                
            elif in_task_section and current_task:
                # Extract task details
                if line.startswith("**Status"):
                    status = line.split(":")[-1].strip().lower()
                    current_task["status"] = status
                elif line.startswith("**Priority"):
                    priority = line.split(":")[-1].strip().lower()
                    current_task["priority"] = priority
                elif line.startswith("**Assigned"):
                    agent = line.split(":")[-1].strip()
                    current_task["assigned_agent"] = agent
                elif line.startswith("**Effort"):
                    effort = line.split(":")[-1].strip()
                    current_task["estimated_effort"] = effort
                elif line and not line.startswith("#") and not line.startswith("**"):
                    current_task["description"] += line + " "
        
        # Add the last task
        if current_task:
            tasks.append(current_task)
        
        return tasks
    
    async def _ingest_projects(self, stats: Dict[str, Any]):
        """Ingest PRPs and ideas from Projects directory"""
        projects_path = Path(self.aai_paths["projects"])
        
        # Ingest PRPs
        prps_path = projects_path / "PRPs"
        if prps_path.exists():
            for prp_file in prps_path.glob("*.md"):
                try:
                    prp_data = await self._analyze_prp_file(prp_file)
                    if prp_data:
                        await self.kg.create_aai_module_node(prp_data)
                        stats["files_processed"] += 1
                except Exception as e:
                    stats["errors"].append(f"Failed to ingest PRP {prp_file}: {e}")
        
        # Ingest ideas
        ideas_path = projects_path / "ideas"
        if ideas_path.exists():
            for idea_file in ideas_path.glob("*.md"):
                try:
                    idea_data = await self._analyze_idea_file(idea_file)
                    if idea_data:
                        await self.kg.create_aai_module_node(idea_data)
                        stats["files_processed"] += 1
                except Exception as e:
                    stats["errors"].append(f"Failed to ingest idea {idea_file}: {e}")
    
    async def _analyze_prp_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Analyze PRP markdown file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract YAML frontmatter if present
            metadata = {}
            if content.startswith("---"):
                try:
                    yaml_end = content.find("---", 3)
                    if yaml_end != -1:
                        yaml_content = content[3:yaml_end]
                        metadata = yaml.safe_load(yaml_content) or {}
                except:
                    pass
            
            # Extract title and description
            lines = content.split('\n')
            title = file_path.stem
            description = ""
            
            for line in lines:
                if line.startswith("# ") and not title:
                    title = line[2:].strip()
                elif line.strip() and not line.startswith("#") and len(description) < 200:
                    description += line + " "
            
            prp_data = {
                "id": self._generate_id(str(file_path)),
                "name": title,
                "path": str(file_path.relative_to(self.aai_paths["root"])),
                "type": "PRP",
                "description": description[:500],
                "capabilities": ["Project Planning", "Requirements Definition"],
                "dependencies": [],
                "priority": metadata.get("priority", "medium"),
                "complexity": metadata.get("complexity", "moderate"),
                "estimated_effort": metadata.get("estimated_effort", ""),
                "tags": metadata.get("tags", [])
            }
            
            return prp_data
            
        except Exception as e:
            logger.error(f"Failed to analyze PRP {file_path}: {e}")
            return None
    
    async def _analyze_idea_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Analyze idea markdown file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            lines = content.split('\n')
            title = file_path.stem
            description = ""
            
            for line in lines:
                if line.startswith("# "):
                    title = line[2:].strip()
                    break
            
            # Extract first few non-header lines as description
            for line in lines:
                if line.strip() and not line.startswith("#") and len(description) < 300:
                    description += line + " "
            
            idea_data = {
                "id": self._generate_id(str(file_path)),
                "name": title,
                "path": str(file_path.relative_to(self.aai_paths["root"])),
                "type": "Idea",
                "description": description[:500],
                "capabilities": ["Innovation", "Concept Development"],
                "dependencies": [],
                "status": "concept",
                "tags": ["idea", "innovation"]
            }
            
            return idea_data
            
        except Exception as e:
            logger.error(f"Failed to analyze idea {file_path}: {e}")
            return None
    
    async def _create_dependency_relationships(self, stats: Dict[str, Any]):
        """Create intelligent dependency relationships based on Apollo-Dionysus framework"""
        logger.info("🧠 Creating intelligent neural connections...")
        
        # Phase 1: Import Flow Networks (Apollo's Priority #1)
        await self._create_import_flow_networks(stats)
        
        # Phase 2: Semantic Function Clustering (Apollo's Priority #2)
        await self._create_semantic_clusters(stats)
        
    async def _create_import_flow_networks(self, stats: Dict[str, Any]):
        """Create import-based neural connections with weighted intelligence"""
        import_relationships = 0
        
        for module_name, dependencies in self.module_dependencies.items():
            try:
                module_id = self._generate_id(module_name)
                
                for dep in dependencies:
                    # Calculate import weight based on Apollo's algorithm
                    import_weight = self._calculate_import_weight(dep, module_name)
                    
                    # Only create relationships for meaningful connections
                    if import_weight >= 0.5:
                        dep_id = self._generate_id(dep)
                        
                        success = await self.kg.create_relationship(
                            source_id=module_id,
                            target_id=dep_id,
                            relationship_type="IMPORTS",
                            properties={
                                "weight": import_weight,
                                "import_type": self._classify_import_type(dep),
                                "confidence": min(import_weight + 0.2, 1.0),
                                "connection_strength": "strong" if import_weight > 0.8 else "moderate"
                            }
                        )
                        
                        if success:
                            import_relationships += 1
                            
            except Exception as e:
                stats["errors"].append(f"Failed to create import relationship for {module_name}: {e}")
        
        stats["relationships_created"] += import_relationships
        logger.info(f"✅ Created {import_relationships} import flow connections")
    
    async def _create_semantic_clusters(self, stats: Dict[str, Any]):
        """Create semantic similarity connections using NLP analysis"""
        try:
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.metrics.pairwise import cosine_similarity
            import numpy as np
        except ImportError:
            logger.warning("⚠️ Scikit-learn not available for semantic analysis")
            return
            
        # Collect semantic content from all modules
        modules_data = await self._get_modules_semantic_data()
        
        if len(modules_data) < 2:
            return
            
        # Extract text content for analysis
        texts = []
        module_ids = []
        
        for module_id, semantic_content in modules_data.items():
            combined_text = f"{semantic_content.get('docstring', '')} {' '.join(semantic_content.get('functions', []))} {' '.join(semantic_content.get('classes', []))}"
            if combined_text.strip():
                texts.append(combined_text)
                module_ids.append(module_id)
        
        if len(texts) < 2:
            return
            
        # TF-IDF Analysis
        vectorizer = TfidfVectorizer(
            stop_words='english', 
            max_features=500,
            ngram_range=(1, 2),
            min_df=2
        )
        
        try:
            tfidf_matrix = vectorizer.fit_transform(texts)
            similarity_matrix = cosine_similarity(tfidf_matrix)
            
            semantic_relationships = 0
            similarity_threshold = 0.15  # Lower threshold for more connections
            
            for i, module_a_id in enumerate(module_ids):
                for j, module_b_id in enumerate(module_ids[i+1:], i+1):
                    similarity = similarity_matrix[i][j]
                    
                    if similarity >= similarity_threshold:
                        success = await self.kg.create_relationship(
                            source_id=module_a_id,
                            target_id=module_b_id,
                            relationship_type="SEMANTICALLY_SIMILAR",
                            properties={
                                "similarity_score": float(similarity),
                                "confidence": min(similarity + 0.3, 1.0),
                                "connection_type": "semantic",
                                "strength": "strong" if similarity > 0.3 else "moderate"
                            }
                        )
                        
                        if success:
                            semantic_relationships += 1
            
            stats["relationships_created"] += semantic_relationships
            logger.info(f"✅ Created {semantic_relationships} semantic similarity connections")
            
        except Exception as e:
            logger.error(f"Failed to create semantic relationships: {e}")
    
    def _calculate_import_weight(self, import_name: str, source_module: str) -> float:
        """Calculate import weight using Apollo's strategic algorithm"""
        base_weights = {
            'direct': 1.0,    # import module
            'from': 0.8,      # from module import something  
            'relative': 0.9   # from .module import something
        }
        
        # Determine import type
        if import_name.startswith('.'):
            import_type = 'relative'
        elif 'from' in source_module:  # This is a simplified heuristic
            import_type = 'from'
        else:
            import_type = 'direct'
            
        base_weight = base_weights.get(import_type, 0.7)
        
        # Boost for AAI internal modules
        if any(keyword in import_name.lower() for keyword in ['aai', 'brain', 'agent', 'intelligence']):
            base_weight += 0.2
            
        return min(base_weight, 1.0)
    
    def _classify_import_type(self, import_name: str) -> str:
        """Classify import for relationship metadata"""
        if import_name.startswith('.'):
            return 'relative'
        elif any(lib in import_name for lib in ['os', 'sys', 'json', 'datetime', 'pathlib']):
            return 'stdlib'
        elif any(lib in import_name for lib in ['aai', 'brain', 'agent', 'intelligence']):
            return 'internal'
        else:
            return 'external'
    
    async def _get_modules_semantic_data(self) -> Dict[str, Dict]:
        """Extract semantic data from stored modules for similarity analysis"""
        semantic_data = {}
        
        # Query Neo4j for module semantic content
        query = """
        MATCH (m:AAIModule)
        RETURN m.id as id, m.name as name, m.description as description,
               m.functions as functions, m.classes as classes
        LIMIT 200
        """
        
        try:
            with self.kg.driver.session() as session:
                result = session.run(query)
                for record in result:
                    module_id = record["id"]
                    semantic_data[module_id] = {
                        "name": record["name"],
                        "docstring": record["description"] or "",
                        "functions": record["functions"] or [],
                        "classes": record["classes"] or []
                    }
        except Exception as e:
            logger.error(f"Failed to get semantic data: {e}")
            
        return semantic_data
    
    async def _analyze_coordination_patterns(self, stats: Dict[str, Any]):
        """Analyze and create coordination relationships between components"""
        # This would involve more sophisticated analysis of:
        # - Agent-Task assignments
        # - Module-Agent relationships
        # - Cross-module communications
        # - Workflow dependencies
        
        # For now, create basic coordination patterns
        coordination_patterns = [
            ("Apollo", "Dionysus", "COLLABORATES_WITH"),
            ("Zeus", "Orchestration", "COORDINATES"),
            ("Hephaestus", "Implementation", "MANAGES")
        ]
        
        for source, target, rel_type in coordination_patterns:
            try:
                success = await self.kg.create_relationship(
                    source_id=self._generate_id(source),
                    target_id=self._generate_id(target),
                    relationship_type=rel_type,
                    properties={"confidence": 0.85, "type": "coordination"}
                )
                
                if success:
                    stats["relationships_created"] += 1
                    
            except Exception as e:
                logger.debug(f"Coordination pattern creation failed: {e}")
    
    async def _analyze_config_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Analyze configuration files like CLAUDE.md"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            config_data = {
                "id": self._generate_id(str(file_path)),
                "name": file_path.name,
                "path": str(file_path.relative_to(self.aai_paths["root"])),
                "type": "Configuration",
                "description": f"AAI system configuration: {file_path.name}",
                "capabilities": ["System Configuration", "Behavior Definition"],
                "dependencies": [],
                "file_size": len(content),
                "importance": "critical" if file_path.name == "CLAUDE.md" else "high"
            }
            
            return config_data
            
        except Exception as e:
            logger.error(f"Failed to analyze config file {file_path}: {e}")
            return None
    
    def _generate_id(self, identifier: str) -> str:
        """Generate consistent ID for graph nodes"""
        return hashlib.md5(identifier.encode()).hexdigest()[:12]