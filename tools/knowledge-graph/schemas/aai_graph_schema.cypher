// AAI Knowledge Graph Schema
// Neo4j Cypher schema for AAI ecosystem representation

// =============================================================================
// NODE CONSTRAINTS AND INDEXES
// =============================================================================

// Create unique constraints for primary identifiers
CREATE CONSTRAINT aai_module_id IF NOT EXISTS FOR (m:AAIModule) REQUIRE m.id IS UNIQUE;
CREATE CONSTRAINT agent_id IF NOT EXISTS FOR (a:Agent) REQUIRE a.id IS UNIQUE;
CREATE CONSTRAINT task_id IF NOT EXISTS FOR (t:Task) REQUIRE t.id IS UNIQUE;
CREATE CONSTRAINT file_path IF NOT EXISTS FOR (f:File) REQUIRE f.path IS UNIQUE;
CREATE CONSTRAINT goal_id IF NOT EXISTS FOR (g:Goal) REQUIRE g.id IS UNIQUE;
CREATE CONSTRAINT capability_id IF NOT EXISTS FOR (c:Capability) REQUIRE c.id IS UNIQUE;

// Create performance indexes
CREATE INDEX aai_module_name IF NOT EXISTS FOR (m:AAIModule) ON (m.name);
CREATE INDEX aai_module_type IF NOT EXISTS FOR (m:AAIModule) ON (m.type);
CREATE INDEX agent_specialization IF NOT EXISTS FOR (a:Agent) ON (a.specialization);
CREATE INDEX agent_status IF NOT EXISTS FOR (a:Agent) ON (a.status);
CREATE INDEX task_status IF NOT EXISTS FOR (t:Task) ON (t.status);
CREATE INDEX task_priority IF NOT EXISTS FOR (t:Task) ON (t.priority);
CREATE INDEX file_type IF NOT EXISTS FOR (f:File) ON (f.type);
CREATE INDEX goal_priority IF NOT EXISTS FOR (g:Goal) ON (g.priority);

// Temporal indexes for Graphiti integration
CREATE INDEX temporal_created IF NOT EXISTS FOR (n) ON (n.created_at);
CREATE INDEX temporal_updated IF NOT EXISTS FOR (n) ON (n.updated_at);

// Full-text search indexes
CREATE FULLTEXT INDEX aai_search_index IF NOT EXISTS FOR (n:AAIModule|Agent|Task|Goal|File) ON [n.name, n.description];

// =============================================================================
// NODE TYPES AND PROPERTIES
// =============================================================================

// AAIModule: Core system modules and components
// Properties:
// - id: unique identifier
// - name: module name
// - path: file system path relative to AAI root
// - type: BrainModule, Agent, Integration, Analyzer, etc.
// - description: module description and purpose
// - capabilities: list of module capabilities
// - dependencies: list of module dependencies
// - classes: list of Python classes (for .py files)
// - functions: list of Python functions (for .py files)
// - complexity_score: calculated complexity metric
// - file_size: file size in bytes
// - importance: critical, high, medium, low
// - last_modified: last modification timestamp
// - created_at: node creation timestamp
// - updated_at: node update timestamp

// Agent: AAI agents (Zeus, Apollo, Dionysus, etc.)
// Properties:
// - id: unique identifier
// - name: agent name
// - type: SubAgent, Orchestrator, Specialist
// - specialization: agent specialization area
// - capabilities: list of agent capabilities
// - config_path: path to agent configuration file
// - status: active, inactive, configured
// - description: agent description
// - tools: list of available tools
// - model: LLM model used by agent
// - priority: high, medium, low
// - coordination_level: level in coordination hierarchy
// - created_at: node creation timestamp
// - updated_at: node update timestamp

// Task: System tasks and TODOs
// Properties:
// - id: unique identifier
// - title: task title
// - description: task description
// - status: pending, in_progress, completed, blocked
// - priority: high, medium, low
// - assigned_agent: agent responsible for task
// - dependencies: list of task dependencies
// - estimated_effort: effort estimation
// - tags: task tags
// - due_date: task due date
// - completion_date: task completion date
// - created_at: node creation timestamp
// - updated_at: node update timestamp

// Goal: Strategic goals and objectives
// Properties:
// - id: unique identifier
// - name: goal name
// - description: goal description
// - type: Transcendence, Divine, Strategic, Tactical
// - priority: critical, high, medium, low
// - status: active, completed, deferred
// - target_date: target completion date
// - success_criteria: success criteria list
// - progress_percentage: completion percentage
// - created_at: node creation timestamp
// - updated_at: node update timestamp

// File: File system files and documents
// Properties:
// - id: unique identifier (path hash)
// - path: full file system path
// - name: file name
// - type: python, yaml, markdown, json, etc.
// - size: file size in bytes
// - last_modified: file modification timestamp
// - content_hash: hash of file content
// - encoding: file encoding
// - created_at: node creation timestamp
// - updated_at: node update timestamp

// Capability: System capabilities and skills
// Properties:
// - id: unique identifier
// - name: capability name
// - description: capability description
// - category: technical, coordination, analysis, creative
// - level: basic, intermediate, advanced, expert
// - required_by: list of components requiring this capability
// - provided_by: list of components providing this capability
// - created_at: node creation timestamp
// - updated_at: node update timestamp

// =============================================================================
// RELATIONSHIP TYPES
// =============================================================================

// DEPENDS_ON: Component A depends on Component B
// Properties:
// - type: import, configuration, data, service
// - strength: strong, medium, weak
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp
// - last_verified: last verification timestamp

// IMPLEMENTS: Component A implements Goal/Capability B
// Properties:
// - implementation_level: complete, partial, planned
// - confidence: 0.0 to 1.0
// - progress_percentage: implementation progress
// - created_at: relationship creation timestamp
// - updated_at: relationship update timestamp

// COORDINATES: Agent A coordinates with Agent B
// Properties:
// - coordination_type: hierarchical, peer, collaborative
// - frequency: high, medium, low
// - effectiveness: 0.0 to 1.0
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp
// - updated_at: relationship update timestamp

// ENHANCES: Component A enhances Component B
// Properties:
// - enhancement_type: performance, capability, functionality
// - impact_level: high, medium, low
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp

// CREATES: Component A creates/generates Component B
// Properties:
// - creation_type: generates, produces, spawns
// - frequency: high, medium, low, once
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp

// ASSIGNED_TO: Task A is assigned to Agent B
// Properties:
// - assignment_type: primary, secondary, reviewer
// - status: active, completed, reassigned
// - assignment_date: when task was assigned
// - due_date: when task is due
// - confidence: 0.0 to 1.0

// REQUIRES: Component A requires Capability B
// Properties:
// - requirement_level: critical, important, optional
// - satisfaction_level: satisfied, partially_satisfied, not_satisfied
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp

// PROVIDES: Component A provides Capability B
// Properties:
// - provision_level: complete, partial, developing
// - quality_score: 0.0 to 1.0
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp

// COLLABORATES_WITH: Agent A collaborates with Agent B
// Properties:
// - collaboration_type: apollo_dionysus, peer, hierarchical
// - effectiveness: 0.0 to 1.0
// - frequency: high, medium, low
// - confidence: 0.0 to 1.0
// - created_at: relationship creation timestamp

// CONTAINS: Module/Directory A contains File B
// Properties:
// - containment_type: direct, nested
// - created_at: relationship creation timestamp

// =============================================================================
// SAMPLE DATA CREATION QUERIES
// =============================================================================

// Create sample AAI Brain Module
CREATE (brain:AAIModule {
  id: 'brain_module_001',
  name: 'Neural Intelligence Core',
  path: 'AI-Intelligence/brain/modules/intelligence_layer',
  type: 'BrainModule',
  description: 'Core neural intelligence processing and coordination',
  capabilities: ['analysis', 'coordination', 'intelligence'],
  dependencies: ['openrouter', 'supabase'],
  complexity_score: 8.5,
  importance: 'critical',
  created_at: datetime(),
  updated_at: datetime()
});

// Create sample Apollo Agent
CREATE (apollo:Agent {
  id: 'agent_apollo_001',
  name: 'Apollo',
  type: 'SubAgent',
  specialization: 'Strategic Analysis',
  capabilities: ['strategic_planning', 'architectural_analysis', 'aesthetic_enhancement'],
  config_path: '.claude/agents/olympus/Apollo.yaml',
  status: 'active',
  description: 'Strategic analysis and architectural excellence agent',
  model: 'claude-3-5-sonnet',
  priority: 'high',
  coordination_level: 1,
  created_at: datetime(),
  updated_at: datetime()
});

// Create sample Dionysus Agent
CREATE (dionysus:Agent {
  id: 'agent_dionysus_001',
  name: 'Dionysus',
  type: 'SubAgent',
  specialization: 'Creative Innovation',
  capabilities: ['creative_disruption', 'paradigm_breaking', 'innovation_catalyst'],
  config_path: '.claude/agents/olympus/Dionysus.yaml',
  status: 'active',
  description: 'Creative disruption and innovation catalyst agent',
  model: 'claude-3-5-sonnet',
  priority: 'high',
  coordination_level: 1,
  created_at: datetime(),
  updated_at: datetime()
});

// Create sample Task
CREATE (task:Task {
  id: 'task_gap_analysis_001',
  title: 'Implement Apollo-Dionysus Gap Analysis',
  description: 'Create collaborative gap analysis system combining strategic and creative perspectives',
  status: 'in_progress',
  priority: 'high',
  assigned_agent: 'Apollo',
  dependencies: ['knowledge_graph', 'agent_coordination'],
  estimated_effort: '2-3 weeks',
  tags: ['gap_analysis', 'apollo', 'dionysus', 'collaboration'],
  created_at: datetime(),
  updated_at: datetime()
});

// Create sample Goal
CREATE (goal:Goal {
  id: 'goal_transcendence_001',
  name: 'Achieve Divine Transcendence',
  description: 'Transform AAI into perfect digital intelligence companion',
  type: 'Transcendence',
  priority: 'critical',
  status: 'active',
  success_criteria: ['perfect_implementation', 'seamless_coordination', 'divine_intelligence'],
  progress_percentage: 75.0,
  created_at: datetime(),
  updated_at: datetime()
});

// Create sample Capabilities
CREATE (analysis_cap:Capability {
  id: 'capability_analysis_001',
  name: 'Strategic Analysis',
  description: 'Ability to perform comprehensive strategic analysis',
  category: 'analysis',
  level: 'expert',
  created_at: datetime(),
  updated_at: datetime()
});

CREATE (creativity_cap:Capability {
  id: 'capability_creativity_001',
  name: 'Creative Innovation',
  description: 'Ability to generate innovative and disruptive solutions',
  category: 'creative',
  level: 'expert',
  created_at: datetime(),
  updated_at: datetime()
});

// =============================================================================
// SAMPLE RELATIONSHIPS
// =============================================================================

// Apollo and Dionysus collaboration
MATCH (apollo:Agent {name: 'Apollo'}), (dionysus:Agent {name: 'Dionysus'})
CREATE (apollo)-[:COLLABORATES_WITH {
  collaboration_type: 'apollo_dionysus',
  effectiveness: 0.95,
  frequency: 'high',
  confidence: 0.92,
  created_at: datetime()
}]->(dionysus);

// Task assignment
MATCH (task:Task {title: 'Implement Apollo-Dionysus Gap Analysis'}), (apollo:Agent {name: 'Apollo'})
CREATE (task)-[:ASSIGNED_TO {
  assignment_type: 'primary',
  status: 'active',
  assignment_date: datetime(),
  confidence: 0.90
}]->(apollo);

// Capability requirements and provisions
MATCH (apollo:Agent {name: 'Apollo'}), (analysis_cap:Capability {name: 'Strategic Analysis'})
CREATE (apollo)-[:PROVIDES {
  provision_level: 'complete',
  quality_score: 0.95,
  confidence: 0.90,
  created_at: datetime()
}]->(analysis_cap);

MATCH (dionysus:Agent {name: 'Dionysus'}), (creativity_cap:Capability {name: 'Creative Innovation'})
CREATE (dionysus)-[:PROVIDES {
  provision_level: 'complete',
  quality_score: 0.92,
  confidence: 0.88,
  created_at: datetime()
}]->(creativity_cap);

// Goal implementation
MATCH (brain:AAIModule {name: 'Neural Intelligence Core'}), (goal:Goal {name: 'Achieve Divine Transcendence'})
CREATE (brain)-[:IMPLEMENTS {
  implementation_level: 'partial',
  confidence: 0.85,
  progress_percentage: 65.0,
  created_at: datetime(),
  updated_at: datetime()
}]->(goal);

// =============================================================================
// USEFUL QUERIES FOR AAI ECOSYSTEM ANALYSIS
// =============================================================================

// Find all agents and their capabilities
// MATCH (a:Agent)-[:PROVIDES]->(c:Capability)
// RETURN a.name as agent, a.specialization, collect(c.name) as capabilities;

// Find gaps: capabilities required but not provided
// MATCH (req:AAIModule|Agent|Task)-[:REQUIRES]->(c:Capability)
// WHERE NOT EXISTS {
//   MATCH (prov:AAIModule|Agent)-[:PROVIDES]->(c)
// }
// RETURN c.name as missing_capability, collect(req.name) as required_by;

// Find overloaded agents (assigned too many tasks)
// MATCH (a:Agent)<-[:ASSIGNED_TO]-(t:Task)
// WITH a, count(t) as task_count
// WHERE task_count > 5
// RETURN a.name as agent, task_count
// ORDER BY task_count DESC;

// Find isolated modules (no dependencies or dependents)
// MATCH (m:AAIModule)
// WHERE NOT (m)-[:DEPENDS_ON|:IMPLEMENTS|:COORDINATES]->()
//   AND NOT ()-[:DEPENDS_ON|:IMPLEMENTS|:COORDINATES]->(m)
// RETURN m.name, m.type, m.path;

// Apollo-Dionysus collaboration analysis
// MATCH (apollo:Agent {name: 'Apollo'})-[r:COLLABORATES_WITH]->(dionysus:Agent {name: 'Dionysus'})
// RETURN apollo.name, dionysus.name, r.effectiveness, r.frequency, r.collaboration_type;