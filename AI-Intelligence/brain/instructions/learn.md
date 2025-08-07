# /learn Command - Enhanced Instructions
*Roman Command Framework v3.0 with Creative Determinism Flow*

## Creative Determinism Execution Flow

### VALIDATE Phase
```xml
<validate cognitive_mode="learning_assessment">
  <step id="learning_system_integrity">
    <action>Check YAML learning files accessibility</action>
    <files>
      - AI-Intelligence/brain/workflows/feedback-learning/problem-echoes.yaml
      - AI-Intelligence/brain/workflows/feedback-learning/global-insights.yaml
      - AI-Intelligence/brain/workflows/feedback-learning/roman-commands.yaml
      - AI-Intelligence/brain/workflows/feedback-learning/learning-log.yaml
    </files>
    <validation>Confirm all learning files are readable and writable</validation>
  </step>
  
  <step id="conversation_context_check">
    <action>Verify conversation contains learnable content</action>
    <analysis>Scan recent messages for learning triggers, errors, breakthroughs, patterns</analysis>
    <threshold>Minimum 1 identifiable learning opportunity</threshold>
  </step>
  
  <step id="feedback_system_status">
    <action>Confirm feedback-learning.md accessibility</action>
    <integration>Verify enhanced_yaml_learning_hook.py functionality</integration>
    <fallback>Manual learning capture if auto-system unavailable</fallback>
  </step>
</validate>
```

### RECALL Phase
```xml
<recall cognitive_mode="pattern_analysis">
  <step id="conversation_history_analysis">
    <action>Analyze recent conversation for learning triggers</action>
    <scope>Last 10-15 exchanges for context</scope>
    <identify>Errors, breakthroughs, insights, recurring patterns</identify>
  </step>
  
  <step id="existing_pattern_check">
    <action>Search YAML files for similar learning contexts</action>
    <method>Context signature matching and keyword analysis</method>
    <files>problem-echoes.yaml, global-insights.yaml, roman-commands.yaml</files>
  </step>
  
  <step id="learning_history_reference">
    <action>Check feedback-learning.md for related entries</action>
    <search>Tag-based and context-based similarity matching</search>
    <cross_reference>Identify potential pattern connections</cross_reference>
  </step>
</recall>
```

### INTUIT Phase  
```xml
<intuit cognitive_mode="learning_classification">
  <step id="learning_type_classification">
    <categories>
      <breakthrough>Major insights, capability discoveries, paradigm shifts</breakthrough>
      <error>Failures, mistakes, incorrect assumptions</error>
      <pattern>Recurring issues, systematic problems</pattern>
      <insight>General learnings, improvements, optimizations</insight>
    </categories>
    <target_file>Determine optimal YAML file for storage</target_file>
  </step>
  
  <step id="cross_domain_assessment">
    <action>Identify learning applications across domains</action>
    <analysis>Determine if learning applies to multiple AAI systems</analysis>
    <impact_scoring>Rate cross-domain applicability (0.0-1.0)</impact_scoring>
  </step>
  
  <step id="importance_evaluation">
    <metrics>
      <effectiveness_potential>0.0-1.0 score</effectiveness_potential>
      <frequency_impact>High/Medium/Low recurrence likelihood</frequency_impact>
      <system_criticality>Critical/High/Medium/Low system impact</system_criticality>
    </metrics>
  </step>
</intuit>
```

### EXECUTE Phase
```xml
<execute cognitive_mode="structured_capture">
  <step id="guided_learning_extraction">
    <prompts>
      <context>"What exactly happened and under what circumstances?"</context>
      <analysis>"What went wrong/right and why did it occur?"</analysis>
      <insight>"What was learned or discovered from this experience?"</insight>
      <protocol>"How can this be prevented/replicated in the future?"</protocol>
      <evidence>"What proof points or examples support this learning?"</evidence>
    </prompts>
  </step>
  
  <step id="yaml_file_update">
    <structure>
      pattern_id: "learn_[hash]"
      description: "[extracted insight]"
      context_tags: [relevant, classification, tags]
      effectiveness_score: 0.0-1.0
      evidence: [proof points]
      frequency: occurrence_count
      last_occurrence: ISO_timestamp
      severity: critical|high|medium|low
    </structure>
    <target>problem-echoes.yaml OR global-insights.yaml OR roman-commands.yaml</target>
  </step>
  
  <step id="feedback_learning_documentation">
    <template>
      ### [Timestamp] | [learning_type] | [Severity] | [Description] (#learn)
      
      **Context**: [What happened and circumstances]
      
      **Analysis**: [What went wrong/right and why]
      
      **Learning**: [What was discovered or understood]
      
      **Protocol**: [Prevention/application steps]
      
      **Evidence**: [Proof points and examples]
      
      **Tag**: #learn #[context_tags]
    </template>
    <file>AI-Intelligence/brain/workflows/feedback-learning.md</file>
  </step>
  
  <step id="searchable_indexing">
    <action>Create context signatures for future retrieval</action>
    <tags>Generate relevant classification and search tags</tags>     
    <triggers>Establish conditions for future pattern activation</triggers>
  </step>
</execute>
```

### REFLECT Phase
```xml
<reflect cognitive_mode="learning_validation">
  <step id="completeness_validation">
    <check>Verify all learning components captured completely</check>
    <required>Context, Analysis, Insight, Protocol, Evidence</required>
    <quality>Ensure actionable and specific learning protocols</quality>
  </step>
  
  <step id="retrievability_test">
    <action>Test pattern matching for future retrieval</action>
    <search>Confirm learning can be found through context signatures</search>
    <accessibility>Validate integration with existing learning ecosystem</accessibility>
  </step>
  
  <step id="confidence_scoring">
    <effectiveness>Rate learning capture effectiveness (70-95%)</effectiveness>
    <importance>Score learning importance for future reference</importance>
    <applicability>Rate cross-domain application potential</applicability>
  </step>
  
  <step id="integration_confirmation">
    <auto_capture>Confirm enhanced_yaml_learning_hook.py integration</auto_capture>
    <cross_reference>Verify connections to existing learning patterns</cross_reference>
    <future_triggers>Establish conditions for pattern application</future_triggers>
  </step>
</reflect>
```

## Agent Coordination Protocol

### Primary Agent: Athena
**Role**: Learning analysis and systematic reasoning
**Responsibilities**:
- Conversation analysis for learning opportunities
- Structured learning extraction and classification
- Confidence scoring and effectiveness evaluation
- MCP server coordination (Sequential, Context7, REF)

### Supporting Agent: Apollo  
**Role**: Learning organization and strategic frameworks
**Responsibilities**:
- Learning pattern organization and aesthetic structure
- Cross-domain learning opportunity identification
- Learning framework development and refinement

### Supporting Agent: Context Manager
**Role**: Cross-session learning preservation
**Responsibilities**:
- Learning context preservation across sessions
- Historical pattern integration and retrieval
- Long-term learning continuity management

## Error Handling & Fallback Procedures

### YAML File Access Failure
```python
if not yaml_files_accessible:
    fallback_to_feedback_learning_md_only()
    log_yaml_access_issue()
    attempt_manual_yaml_recovery()
```

### Learning Context Insufficient
```python
if learning_context_minimal:
    prompt_user_for_additional_context()
    analyze_broader_conversation_history()
    identify_implicit_learning_opportunities()
```

### Auto-Capture System Failure
```python
if enhanced_yaml_hook_unavailable:
    manual_learning_capture_mode()
    document_system_limitation()
    provide_manual_documentation_guidance()
```

## Learning Documentation Templates

### Breakthrough Learning Template
```yaml
breakthrough_patterns:
  pattern_name: "[Descriptive breakthrough name]"
  context: "[Circumstances leading to breakthrough]"
  discovery_method: "[How breakthrough was achieved]"
  success_evidence: "[Proof of breakthrough effectiveness]"
  replication_notes: "[Steps to replicate breakthrough]"
  paradigm_shift: "[What fundamental understanding changed]"
  effectiveness_score: 0.8-1.0
```

### Error Learning Template  
```yaml
error_patterns:
  echo_pattern: "[Description of recurring error]"
  context_signatures: [error_identification_tags]
  prevention_protocol: "[Steps to prevent recurrence]"
  resolution_effectiveness: 0.0-1.0
  severity: critical|high|medium|low
  occurrence_tracking: timestamp_and_frequency_data
```

### Insight Learning Template
```yaml
insight_patterns:
  description: "[General learning or improvement discovered]"
  context_tags: [classification_and_search_tags]
  application_domains: [areas_where_insight_applies]
  effectiveness_score: 0.6-0.9
  evidence: [supporting_examples_and_proof_points]
```

## Cognitive Enhancement Integration

### Reflex Pattern Checking
- Pre-execution check of learned patterns for current context
- Automatic application of relevant prevention protocols
- Pattern-based decision enhancement and optimization

### Ambiguity Intelligence Logging
- Capture decision uncertainty during learning classification
- Document learning confidence levels and reasoning
- Track ambiguous situations for future pattern development

### Temporal Threading
- Connect current learning to historical patterns
- Maintain learning continuity across sessions
- Enable progressive learning refinement and improvement

---

**Learning Command Execution Complete**: Systematic learning capture with Roman Framework v3.0 integration and cognitive enhancement features.