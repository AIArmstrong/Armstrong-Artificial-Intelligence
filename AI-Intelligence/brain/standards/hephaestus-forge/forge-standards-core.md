# Hephaestus Forge Standards Core

## B-MAD Enhanced Development Framework

### Critical Rules (MANDATORY for AI Agents)
Based on B-MAD Architecture Template (Lines 441-486):

1. **Executable Purpose**: Every function must have executable purpose - no placeholder code
2. **Error Handling**: All code blocks must include error handling and logging  
3. **Dependency Validation**: Dependencies must be validated before import
4. **Type Hints**: Type hints required for all function parameters
5. **Existing Module Priority**: Use AAI's existing modules - never reinvent
6. **Roman Command Patterns**: Follow Roman command patterns for consistency
7. **MCP Coordination**: MCP server coordination must use established patterns

### Task Breakdown Framework
Based on B-MAD Story Template (Lines 54-66):

```markdown
- [ ] Main Task (AC: # if applicable)
  - [ ] Subtask 1.1...
  - [ ] Subtask 1.2...
- [ ] Main Task 2 (AC: # if applicable)  
  - [ ] Subtask 2.1...
```

### Development Record Requirements
Based on B-MAD Story Template (Lines 102-136):

- **Agent Model Used**: Record specific AI agent model and version
- **Debug Log References**: Reference debug logs generated during development
- **Completion Notes**: Notes about task completion and issues encountered
- **File List**: All files created, modified, or affected during implementation

### Quality Validation Gates

#### Forge Standards Validation
```python
def validate_forge_standards(code: str, context: dict) -> ValidationReport:
    """Validate code against forge standards"""
    validation = ValidationReport()
    
    # B-MAD Critical Rules
    validation.executable_check = has_executable_purpose(code)
    validation.error_handling_check = has_error_handling(code)
    validation.dependency_check = validates_dependencies(code)
    validation.type_hints_check = has_type_hints(code)
    
    # AAI Integration
    validation.module_reuse_check = uses_existing_modules(code, context)
    validation.roman_pattern_check = follows_roman_patterns(code)
    validation.mcp_integration_check = uses_mcp_patterns(code)
    
    return validation
```

#### B-MAD Compliance Scoring
- **Architecture Alignment**: 95%+ adherence to B-MAD architectural standards
- **Story Template Compliance**: 90%+ correct task breakdown hierarchy
- **Dev Record Completeness**: 98%+ comprehensive tracking requirements met
- **Integration Success**: 95%+ successful AAI module integration

### High-Vitality Module Integration

#### CTR Task System (95% Compatibility)
```python
class CTRIntegration:
    def sync_bmad_story_to_ctr(self, story: BMadStory) -> List[CTRTask]:
        """Convert B-MAD story format to CTR tasks"""
        ctr_tasks = []
        for task in story.tasks:
            ctr_task = CTRTask(
                title=task.title,
                description=task.description,
                acceptance_criteria=task.acceptance_criteria,
                priority=task.priority,
                assigned_agent=task.assigned_agent,
                tags=task.tags
            )
            ctr_tasks.append(ctr_task)
        return ctr_tasks
```

#### MAST LLM-Judge Integration (94% Compatibility) 
```python
class MASTIntegration:
    def correlate_performance_issues(self, code: str, performance_data: dict) -> CorrelationReport:
        """Correlate performance issues with code vulnerabilities"""
        mast_analysis = self.mast_judge.analyze_code(code)
        performance_correlation = self.correlate_with_performance(mast_analysis, performance_data)
        return CorrelationReport(mast_analysis, performance_correlation)
```

### Implementation Patterns

#### Systematic Development Workflow
1. **Requirements Analysis**: Parse B-MAD story requirements
2. **Task Breakdown**: Create hierarchical task structure
3. **Module Assessment**: Identify existing AAI modules to leverage
4. **Implementation Planning**: Design with forge standards compliance
5. **Code Generation**: Build with quality gates and validation
6. **Development Tracking**: Maintain comprehensive records
7. **Quality Validation**: Verify B-MAD compliance and integration success

#### Multi-Agent Coordination
```python
class MultiAgentForgeCoordination:
    def coordinate_development_project(self, requirements: dict) -> ProjectPlan:
        """Coordinate multi-agent development using forge standards"""
        project_plan = ProjectPlan()
        
        # Apollo: Aesthetic architecture design
        project_plan.architecture = self.delegate_to_apollo(requirements)
        
        # Dionysus: Innovation and creative solutions
        project_plan.innovations = self.delegate_to_dionysus(requirements)
        
        # Hephaestus: Implementation with forge standards
        project_plan.implementation = self.implement_with_forge_standards(
            project_plan.architecture, 
            project_plan.innovations
        )
        
        return project_plan
```

### Forge Workflow Protocol

#### Standard Forge Operation
1. **Initialize Forge Context**: Load B-MAD templates and AAI modules
2. **Apply Forge Standards**: Validate against critical rules 
3. **Generate Implementation**: Build with existing module integration
4. **Track Development**: Maintain B-MAD dev agent record
5. **Validate Quality**: Check B-MAD compliance and integration success
6. **Sync with CTR**: Update task status and progress metrics

#### Advanced Forge Capabilities
- **Intelligent Module Detection**: Automatically identify relevant AAI modules
- **B-MAD Compliance Scoring**: Real-time adherence measurement
- **Quality Gate Automation**: Automatic validation pipeline execution
- **Multi-Agent Orchestration**: Coordinate complex development projects
- **Comprehensive Reporting**: Generate detailed development records

This forge standards core provides the foundation for systematic, B-MAD enhanced development that leverages AAI's intelligence infrastructure while maintaining disciplined quality and comprehensive tracking.