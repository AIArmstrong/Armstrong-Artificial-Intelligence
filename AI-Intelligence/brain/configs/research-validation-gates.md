# Research Validation Gates Configuration

## Blocking Validation Gates

### Gate 1: System Prerequisites
- **Name**: system_prerequisites_validation
- **Type**: blocking
- **Threshold**: 100% compliance required
- **Components**:
  - Claude.md loaded and accessible
  - AAI-SYSTEM-ALMANAC.yaml loaded for existing solution detection
  - Standards files loaded from brain/configs/
  - Dashboard access validated

### Gate 2: Research Objective Validation
- **Name**: research_objective_validation
- **Type**: blocking
- **Threshold**: 70% confidence minimum
- **Components**:
  - Objective clarity and specificity
  - Scope definition and boundaries
  - Methodology compatibility assessment
  - Existing solution conflict detection

### Gate 3: Methodology Framework Validation
- **Name**: methodology_framework_validation
- **Type**: verified
- **Threshold**: 85% compliance required
- **Components**:
  - B-MAD template loading success
  - Epistemological checkpoint integration
  - Research type classification accuracy
  - Validation checkpoint placement

### Gate 4: Tool Coordination Validation
- **Name**: tool_coordination_validation
- **Type**: blocking
- **Threshold**: 80% confidence in tool selection
- **Components**:
  - MCP server selection logic
  - Parallel execution strategy validation
  - Fallback mechanism preparation
  - Hook integration verification

### Gate 5: Research Quality Validation
- **Name**: research_quality_validation
- **Type**: blocking
- **Threshold**: 75% confidence minimum
- **Components**:
  - Content depth achievement (30-100 page standard)
  - Source reliability assessment
  - Knowledge justification presence
  - Confidence scoring accuracy

### Gate 6: Integration Readiness Validation
- **Name**: integration_readiness_validation
- **Type**: verified
- **Threshold**: 80% PRP readiness score
- **Components**:
  - PRP generation compatibility
  - Standards documentation updates
  - Follow-up task generation
  - Workflow coordination preparation

## Error Recovery Protocols

### Existing Solution Conflict Recovery
```python
if existing_solutions_detected:
    present_alternatives_to_user()
    offer_enhancement_vs_new_research()
    enable_differentiation_strategy()
    if unresolvable:
        escalate_with_existing_solution_details()
```

### Research Quality Recovery
```python
if research_confidence < threshold:
    deploy_secondary_tools()
    apply_alternative_methodologies()
    increase_depth_targets()
    if still_failing:
        enable_manual_intervention_mode()
```

### Integration Preparation Recovery
```python
if prp_readiness_fails:
    generate_basic_integration_recommendations()
    create_manual_integration_steps()
    enable_standalone_research_mode()
    if critical_failure:
        escalate_with_partial_integration_plan()
```

## Confidence Scoring Framework

### Objective Confidence Scoring
- **Clarity**: 0-25 points (specific, measurable, achievable)
- **Scope**: 0-25 points (well-defined boundaries, realistic)
- **Methodology Fit**: 0-25 points (appropriate for objective type)
- **Novelty**: 0-25 points (not duplicating existing solutions)

### Research Quality Scoring
- **Content Depth**: 0-30 points (meets 30-100 page standard)
- **Source Reliability**: 0-25 points (official documentation priority)
- **Knowledge Justification**: 0-25 points (epistemological validation)
- **Actionability**: 0-20 points (leads to implementable insights)

### Integration Readiness Scoring
- **PRP Compatibility**: 0-40 points (problem, solution, requirements defined)
- **Standards Integration**: 0-30 points (patterns extracted for reuse)
- **Workflow Preparation**: 0-30 points (next steps clearly defined)

## Hook Integration Points

### PreToolUse Hooks
- **existing_solution_detection**: Query almanac before research start
- **methodology_selection**: Validate B-MAD template availability
- **tool_coordination_setup**: Verify MCP server accessibility

### Research Execution Hooks
- **confidence_monitoring**: Real-time quality assessment
- **depth_tracking**: Progress toward 30-100 page standard
- **epistemological_validation**: Continuous knowledge justification

### PostToolUse Hooks
- **standards_documentation**: Extract successful patterns
- **almanac_update**: Prevent future duplication
- **integration_preparation**: Setup PRP generation workflow

## Quality Assurance Metrics

### Research Excellence Standards
- **Minimum Confidence**: 75%
- **Depth Achievement**: 85% of target
- **Methodology Compliance**: 90%
- **Integration Readiness**: 80%

### Performance Targets
- **Research Planning Time**: < 60 seconds
- **Execution Time**: < 30 minutes
- **Validation Time**: < 2 minutes
- **Integration Preparation**: < 5 minutes

### Success Indicators
- Zero blocking validation failures
- 95%+ user satisfaction with research quality
- 90%+ successful PRP generation from research
- 85%+ pattern reuse in future research projects