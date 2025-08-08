<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE prp_generation_instructions [
  <!ELEMENT prp_generation_instructions (metadata, roman_instruction)>
  <!ELEMENT metadata (description, version, encoding, command, intelligence_profile, bmad_integration, xml_schema_version)>
  <!ELEMENT intelligence_profile (#PCDATA)>
  <!ELEMENT bmad_integration (#PCDATA)>
  <!ELEMENT xml_schema_version (#PCDATA)>
  <!ELEMENT roman_instruction ANY>
  <!ELEMENT process_flow ANY>
  <!ATTLIST roman_instruction 
            xmlns:b-mad CDATA #IMPLIED
            xmlns:aai CDATA #IMPLIED
            xmlns:forge CDATA #IMPLIED
            xmlns:workflow CDATA #IMPLIED
            xmlns:research CDATA #IMPLIED>
  <!ATTLIST process_flow
            xmlns:workflow CDATA #IMPLIED
            xmlns:b-mad CDATA #IMPLIED
            xmlns:aai CDATA #IMPLIED
            xmlns:forge CDATA #IMPLIED
            xmlns:research CDATA #IMPLIED
            schema_version CDATA #IMPLIED>
]>

<prp_generation_instructions xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" 
                           xsi:noNamespaceSchemaLocation="prp-generation-schema.xsd">

<metadata>
  <description>Enhanced v3.5 PRP Generation Instructions with Parallel Agent Coordination</description>
  <version>3.5</version>
  <encoding>UTF-8</encoding>
  <command>generate-prp</command>
  <intelligence_profile type="array">
    <layer>MEMORY</layer>
    <layer>RESEARCH</layer>
    <layer>HYBRID_RAG</layer>
    <layer>REASONING</layer>
    <layer>TOOL_SELECTION</layer>
    <layer>BMAD_INTEGRATION</layer>
  </intelligence_profile>
  <chronos_coordination>enabled</chronos_coordination>
  <token_optimization>superclaude</token_optimization>
  <pre_task_awareness>smart</pre_task_awareness>
  <xml_schema_version>3.5</xml_schema_version>
</metadata>

# Enhanced v3.5 PRP Generation Instructions

<?xml version="1.0" encoding="UTF-8"?>
<roman_instruction xmlns:aai="http://aai.system/commands"
                  xmlns:cognitive="http://aai.system/cognitive"
                  xmlns:chronos="http://aai.system/chronos"
                  xmlns:reflex="http://aai.system/reflex">
  
  <ai_meta>
    <parsing_rules>
      Process XML blocks first for structured data
      Execute instructions in sequential order
      Smart Claude.md checking: Only when system may need AAI source reference
      Use blocking validations for critical checkpoints
      Claude spawns agents, Chronos coordinates them
      Apply SuperClaude compression throughout
    </parsing_rules>
    <command>/generate-prp</command>
    <command_id>roman.generate-prp.v3.5</command_id>
    <cognitive_mode>aware_determinism</cognitive_mode>
    <reflex_key>command/generate-prp/cognitive_thread</reflex_key>
    <chronos_coordination>enabled</chronos_coordination>
    <token_optimization>superclaude</token_optimization>
    <pre_task_awareness>smart</pre_task_awareness>
  </ai_meta>
  
  <aware_determinism_flow>
    <phase name="prepare" cognitive_gate="pre_task_awareness">
      <claude_md_check required="true" />
      <active_learning_check location="/AI-Intelligence/brain/workflows/feedback-learning.md" 
                           search_pattern="generate-prp|command/generate-prp" />
      <almanac_verification location="/mnt/c/Users/Brandon/AAI/Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml" />
      <standards_reference location="/AI-Intelligence/brain/standards/" />
    </phase>
    <phase name="validate" cognitive_gate="truth_assessment" />
    <phase name="recall" cognitive_gate="pattern_recognition" />
    <phase name="coordinate" cognitive_gate="parallel_orchestration" chronos="true" />
    <phase name="execute" cognitive_gate="parallel_execution" />
    <phase name="reflect" cognitive_gate="wisdom_integration" />
  </aware_determinism_flow>
  
  <chronos_coordination>
    <coordination_model>
      <spawning>claude_only</spawning>
      <management>chronos_coordinates</management>
      <communication>direct_handoff</communication>
    </coordination_model>
    <agent_deployment mode="parallel">
      <primary_agent role="execution" confidence_weight="0.85" />
      <support_agent role="research" confidence_weight="0.70" />
      <review_agent role="validation" confidence_weight="0.60" />
    </agent_deployment>
    <superclaude_compression>
      <symbols>→ ⇒ ✅ ❌ ⚡ ‖ &</symbols>
      <abbreviations>cfg→configuration, impl→implementation, exec→execution</abbreviations>
      <elimination>articles, verbose_status, redundant_context</elimination>
      <target_reduction>25-35%</target_reduction>
    </superclaude_compression>
  </chronos_coordination>
  
  <cognitive_preservation>
    <ambiguity_intelligence enabled="true" />
    <temporal_threading enabled="true" />
    <reflex_preparation enabled="true" />
  </cognitive_preservation>

  <reflex_learning_integration>
    <smart_awareness_protocol>
      <claude_md_check>
        <trigger>when_system_thinks_aai_reference_needed</trigger>
        <condition>if_considering_external_source → check_aai_first</condition>
        <location>/mnt/c/Users/Brandon/AAI/CLAUDE.md</location>
      </claude_md_check>
      <active_learning_check>
        <location>/AI-Intelligence/brain/workflows/feedback-learning.md</location>
        <search_pattern>generate-prp|command/generate-prp</search_pattern>
        <apply>historical_insights, innovations, tension_point_awareness, blindspot_prevention</apply>
      </active_learning_check>
    </smart_awareness_protocol>
    <post_execution_capture>
      <timing>immediately_after_execution</timing>
      <location>/AI-Intelligence/brain/workflows/feedback-learning.md</location>
      <template>
        <insight>What surprised you or clarified the problem structure?</insight>
        <innovation>What unconventional angle improved your output?</innovation>
        <tension_point>What felt ambiguous, risky, or unclear but might hold value?</tension_point>
        <blindspot_alert>What did you dismiss that might be worth re-checking?</blindspot_alert>
      </template>
    </post_execution_capture>
  </reflex_learning_integration>

</ai_meta>
  
  <aai_intelligence namespace="aai:core" version="2.0">
    <layer name="MEMORY" priority="1" enabled="true">
      <description>Load PRP patterns from previous successful projects and user preferences</description>
      <data_sources>
        <source type="pattern_library">/mnt/c/Users/Brandon/AAI/examples/</source>
        <source type="user_preferences">/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/cache/</source>
      </data_sources>
      <confidence_threshold>85</confidence_threshold>
    </layer>
    <layer name="RESEARCH" priority="2" enabled="true">
      <description>Comprehensive documentation scraping with Jina API (30-100 pages)</description>
      <parameters>
        <minimum_pages>30</minimum_pages>
        <maximum_pages>100</maximum_pages>
        <api_integration>jina</api_integration>
        <quality_threshold>95</quality_threshold>
      </parameters>
    </layer>
    <layer name="HYBRID_RAG" priority="3" enabled="true">
      <description>Vector+graph search with knowledge synthesis and confidence scoring</description>
      <components>
        <vector_search enabled="true" similarity_threshold="0.85" />
        <graph_traversal enabled="true" max_depth="3" />
        <knowledge_synthesis enabled="true" confidence_threshold="0.95" />
      </components>
    </layer>
    <layer name="REASONING" priority="4" enabled="true">
      <description>O1-style reasoning chains with WHY explanations and alternatives</description>
      <reasoning_config>
        <style>o1_reasoning</style>
        <explanation_depth>comprehensive</explanation_depth>
        <alternative_approaches minimum="2" maximum="3" />
        <confidence_scoring enabled="true" range="85-95" />
      </reasoning_config>
    </layer>
    <layer name="TOOL_SELECTION" priority="5" enabled="true">
      <description>Optimal tool chain selection for research and validation phases</description>
      <selection_criteria>
        <efficiency_score minimum="80" />
        <integration_compatibility minimum="90" />
        <parallel_execution enabled="true" />
      </selection_criteria>
    </layer>
    <layer name="FOUNDATION" priority="6" enabled="true">
      <description>Quality validation and structural analysis baseline</description>
      <validation_gates>
        <quality_threshold>90</quality_threshold>
        <structural_analysis enabled="true" />
        <performance_metrics enabled="true" />
      </validation_gates>
    </layer>
    <layer name="BMAD_INTEGRATION" priority="7" enabled="true">
      <description>B-MAD methodology integration with forge standards</description>
      <b-mad:components>
        <b-mad:architecture_template compliance="98%" />
        <b-mad:story_template compliance="95%" />
        <b-mad:dev_record compliance="97%" />
        <forge:standards critical_rules="7" enforcement="mandatory" />
      </b-mad:components>
    </layer>
  </aai_intelligence>
  
  <standards_integration namespace="forge:standards" version="2.0">
    <standard_files type="ordered_execution">
      <file priority="1" mandatory="true">
        <path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/command-protocols.md</path>
        <purpose>Execution rules and command protocols</purpose>
        <validation_type>protocol_compliance</validation_type>
      </file>
      <file priority="2" mandatory="true">
        <path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/validation-gates.md</path>
        <purpose>Checkpoint definitions and validation gates</purpose>
        <validation_type>gate_definitions</validation_type>
      </file>
      <file priority="3" mandatory="true">
        <path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/error-templates.md</path>
        <purpose>Consistent error messaging and templates</purpose>
        <validation_type>error_consistency</validation_type>
      </file>
      <file priority="4" mandatory="true">
        <path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/intelligence-defaults.md</path>
        <purpose>Smart module loading and intelligence defaults</purpose>
        <validation_type>intelligence_configuration</validation_type>
      </file>
    </standard_files>
    <roman_controller>
      <initialization_context>PRP_GENERATION</initialization_context>
      <execution_mode>enterprise_grade</execution_mode>
      <validation_level>blocking</validation_level>
      <b-mad:integration enabled="true" compliance_threshold="95%" />
    </roman_controller>
  </standards_integration>
  
  <creative_cortex namespace="aai:creative" version="2.0">
    <component name="Smart_PRP_DNA" enabled="true">
      <description>Extract reusable components from high-scoring PRPs</description>
      <functionality>
        <pattern_extraction enabled="true" success_threshold="85" />
        <component_reuse enabled="true" adaptation_level="contextual" />
        <learning_integration enabled="true" feedback_loop="continuous" />
      </functionality>
    </component>
    <component name="Authority_Weighted_Research" enabled="true">
      <description>Tri-stream research with quality scoring</description>
      <research_streams>
        <stream name="official_documentation" weight="1.0" priority="highest" />
        <stream name="verified_community" weight="0.8" priority="high" />
        <stream name="expert_content" weight="0.6" priority="medium" />
      </research_streams>
      <quality_scoring enabled="true" minimum_threshold="95" />
    </component>
    <component name="Complexity_Aware_Planning" enabled="true">
      <description>Multi-strategy generation with risk assessment</description>
      <strategies>
        <strategy name="mvp" complexity="low" risk="minimal" />
        <strategy name="enhanced" complexity="medium" risk="moderate" />
        <strategy name="future_proof" complexity="high" risk="managed" />
      </strategies>
      <risk_assessment enabled="true" heat_map="visual" />
    </component>
    <component name="Auto_Prerequisite_Provisioner" enabled="true">
      <description>Auto-detect and list required prerequisites</description>
      <detection_scope>
        <packages enabled="true" />
        <tools enabled="true" />
        <dependencies enabled="true" />
        <environment_variables enabled="true" />
        <configuration_files enabled="true" />
      </detection_scope>
    </component>
    <component name="Bias_Gap_Auditor" enabled="true">
      <description>Comprehensive coverage validation and gap detection</description>
      <auditing_criteria>
        <source_diversity enabled="true" minimum_threshold="90" />
        <perspective_balance enabled="true" echo_chamber_detection="true" />
        <coverage_scoring enabled="true" feature_completeness="90" />
        <blind_spot_identification enabled="true" />
      </auditing_criteria>
    </component>
  </creative_cortex>
  
  <quality_requirements namespace="forge:quality" version="2.0">
    <confidence_metrics>
      <minimum_confidence unit="percentage" validation="blocking">85</minimum_confidence>
      <target_confidence unit="percentage" optimal="true">95</target_confidence>
      <confidence_range min="85" max="98" />
    </confidence_metrics>
    <research_standards>
      <quality_threshold unit="percentage" mandatory="true">95</quality_threshold>
      <depth_requirements>
        <minimum_pages>30</minimum_pages>
        <optimal_pages>100</optimal_pages>
        <official_source_ratio minimum="0.8" />
      </depth_requirements>
    </research_standards>
    <prp_completion_metrics>
      <completion_score unit="percentage" threshold="90">90</completion_score>
      <technical_accuracy unit="percentage" threshold="95">95</technical_accuracy>
      <implementation_clarity unit="percentage" threshold="85">85</implementation_clarity>
    </prp_completion_metrics>
    <approval_gates>
      <user_approval required="true" blocking="true" />
      <readiness_assessment required="true" threshold="85" />
      <b-mad:compliance_check required="true" threshold="95" />
    </approval_gates>
    <validation_framework>
      <xml_schema_validation enabled="true" />
      <b-mad:methodology_compliance enabled="true" />
      <forge:standards_enforcement enabled="true" />
    </validation_framework>
  </quality_requirements>
</ai_meta>

<process_flow xmlns:workflow="http://aai.workflow/2.0" 
             xmlns:b-mad="http://bmad.methodology/2.0" 
             xmlns:aai="http://aai.intelligence/core" 
             xmlns:forge="http://hephaestus.forge/standards"
             xmlns:research="http://aai.research/standards" 
             schema_version="2.0">

<step number="1" name="prepare_phase" cognitive_gate="pre_task_awareness">
  <step_metadata schema_version="2.0" xml_compliant="true">
    <prerequisites type="validation_checklist">
      <prerequisite name="claude_md_loaded" required="true" 
                   validation_type="file_existence" 
                   file_path="/mnt/c/Users/Brandon/AAI/CLAUDE.md">true</prerequisite>
      <prerequisite name="standards_loaded" required="true" 
                   validation_type="module_loading">
        <standard_files>
          <file>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/command-protocols.md</file>
          <file>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/validation-gates.md</file>
        </standard_files>
      </prerequisite>
      <prerequisite name="dashboard_current" required="true" 
                   validation_type="timestamp_check" 
                   max_age="300">true</prerequisite>
      <prerequisite name="user_input_validated" required="true" 
                   validation_type="input_validation" 
                   b-mad:story_format="true">true</prerequisite>
    </prerequisites>
    <validation type="blocking" enforcement="strict" />
    <creates output_type="system_context" namespace="aai:core" />
    <timeout unit="seconds" value="60" />
    <retry_attempts max="3" backoff="exponential" />
  </step_metadata>
  
  <prerequisite_validation namespace="forge:validation" version="2.0">
    <check name="claude_md_loaded" priority="1" blocking="true">
      <condition type="memory_validation">
        <expression>memory.claude_md_content != null</expression>
        <validation_criteria>
          <file_loaded>true</file_loaded>
          <content_parsed>true</content_parsed>
          <b-mad:integration_ready>true</b-mad:integration_ready>
        </validation_criteria>
      </condition>
      <error_template type="blocking_error" severity="critical">
        <error_code>PREREQUISITE_001</error_code>
        <message>BLOCKING ERROR: Claude.md must be loaded before PRP generation.</message>
        <required_actions type="ordered_list">
          <action priority="1" mandatory="true">
            <description>Read /mnt/c/Users/Brandon/AAI/CLAUDE.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/CLAUDE.md</file_path>
            <validation_type>file_content_validation</validation_type>
          </action>
          <action priority="2" mandatory="true">
            <description>Load brain/standards/command-protocols.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/command-protocols.md</file_path>
            <validation_type>standards_loading</validation_type>
          </action>
          <action priority="3" mandatory="true">
            <description>Load brain/standards/intelligence-defaults.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/intelligence-defaults.md</file_path>
            <validation_type>intelligence_configuration</validation_type>
          </action>
          <action priority="4" mandatory="true">
            <description>Confirm system readiness before proceeding</description>
            <validation_type>system_readiness_check</validation_type>
            <b-mad:compliance_check enabled="true" />
          </action>
        </required_actions>
        <blocking_message>This is a BLOCKING validation - execution cannot continue.</blocking_message>
      </error_template>
    </check>
    
    <check name="standards_loaded" priority="2" blocking="true">
      <condition type="standards_validation">
        <expression>standards.command_protocols_loaded == true</expression>
        <validation_criteria>
          <command_protocols_loaded>true</command_protocols_loaded>
          <validation_gates_loaded>true</validation_gates_loaded>
          <error_templates_loaded>true</error_templates_loaded>
          <forge:standards_initialized>true</forge:standards_initialized>
        </validation_criteria>
      </condition>
      <error_template type="blocking_error" severity="critical">
        <error_code>PREREQUISITE_002</error_code>
        <message>BLOCKING ERROR: Command standards must be loaded before execution.</message>
        <required_actions type="ordered_list">
          <action priority="1" mandatory="true">
            <description>Load brain/standards/command-protocols.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/command-protocols.md</file_path>
            <validation_type>protocol_loading</validation_type>
          </action>
          <action priority="2" mandatory="true">
            <description>Load brain/standards/validation-gates.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/validation-gates.md</file_path>
            <validation_type>gate_definitions</validation_type>
          </action>
          <action priority="3" mandatory="true">
            <description>Load brain/standards/error-templates.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards/error-templates.md</file_path>
            <validation_type>template_loading</validation_type>
          </action>
          <action priority="4" mandatory="true">
            <description>Initialize smart module loading protocol</description>
            <validation_type>module_initialization</validation_type>
            <b-mad:integration enabled="true" />
          </action>
        </required_actions>
        <rationale>Standards ensure consistent command execution and proper validation placement.</rationale>
      </error_template>
    </check>
    
    <check name="dashboard_current" priority="3" blocking="true">
      <condition type="timestamp_validation">
        <expression>dashboards.last_update &lt; 5_minutes</expression>
        <validation_criteria>
          <max_age_minutes>5</max_age_minutes>
          <file_exists>true</file_exists>
          <content_current>true</content_current>
        </validation_criteria>
      </condition>
      <error_template type="blocking_error" severity="high">
        <error_code>PREREQUISITE_003</error_code>
        <message>BLOCKING ERROR: Dashboard must be current before new task.</message>
        <required_actions type="ordered_list">
          <action priority="1" mandatory="true">
            <description>Update /mnt/c/Users/Brandon/AAI/dashboards/status.md</description>
            <file_path>/mnt/c/Users/Brandon/AAI/dashboards/status.md</file_path>
            <validation_type>dashboard_update</validation_type>
          </action>
          <action priority="2" mandatory="true">
            <description>Log current task initiation</description>
            <validation_type>task_logging</validation_type>
            <log_level>info</log_level>
          </action>
          <action priority="3" mandatory="true">
            <description>Confirm dashboard reflects current state</description>
            <validation_type>state_verification</validation_type>
          </action>
        </required_actions>
        <rationale>This prevents the "dashboard skip" issue identified in system analysis.</rationale>
      </error_template>
    </check>
  </prerequisite_validation>
  
  <instructions>
    ACTION: Execute v3.5 prepare phase with comprehensive pre-task awareness
    
    1. **Smart CLAUDE.md Check**: Only when system thinks AAI reference needed
    2. **Active Learning Check**: Search feedback-learning.md for "generate-prp" patterns
    3. **Almanac Verification**: Check existing solutions in AAI-SYSTEM-ALMANAC.yaml
    4. **Standards Reference**: Review brain/standards/ for similar challenge patterns
    5. **Context Integration**: Merge awareness insights into PRP generation context
    
    VERIFY: Pre-task awareness complete → preparation phase validated
    LOG: Prepare phase completed → awareness context established
    CHRONOS_UPDATE: "Pre-task awareness complete → parallel coordination ready"
  </instructions>
</step>

<step number="2" name="validate_phase" cognitive_gate="truth_assessment">
  <step_metadata schema_version="2.0" xml_compliant="true">
    <requires step="system_initialization" status="complete" validation="mandatory" />
    <activates type="intelligence_layers" namespace="aai:core">
      <layer name="MEMORY" priority="1" enabled="true">
        <functionality>PRP pattern recognition and user preferences</functionality>
        <data_sources>/mnt/c/Users/Brandon/AAI/examples/</data_sources>
        <b-mad:pattern_extraction enabled="true" />
      </layer>
      <layer name="RESEARCH" priority="2" enabled="true">
        <functionality>Documentation scraping preparation with Jina API</functionality>
        <api_integration>jina</api_integration>
        <minimum_pages>30</minimum_pages>
      </layer>
      <layer name="REASONING" priority="3" enabled="true">
        <functionality>Analysis framework setup with O1-style chains</functionality>
        <reasoning_type>o1_style</reasoning_type>
        <confidence_scoring enabled="true" range="85-95" />
      </layer>
      <layer name="HYBRID_RAG" priority="4" enabled="true">
        <functionality>Knowledge synthesis preparation</functionality>
        <vector_search enabled="true" />
        <graph_traversal enabled="true" />
      </layer>
      <layer name="TOOL_SELECTION" priority="5" enabled="true">
        <functionality>Optimal tool chain coordination</functionality>
        <parallel_execution enabled="true" />
      </layer>
      <layer name="FOUNDATION" priority="6" enabled="true">
        <functionality>Quality validation baseline</functionality>
        <quality_threshold>90</quality_threshold>
      </layer>
      <layer name="BMAD_INTEGRATION" priority="7" enabled="true">
        <functionality>B-MAD methodology integration</functionality>
        <b-mad:compliance_threshold>95</b-mad:compliance_threshold>
        <forge:standards_enforcement enabled="true" />
      </layer>
    </activates>
    <validation type="verified" enforcement="strict" />
    <creates output_type="intelligence_context" namespace="aai:intelligence" />
    <timeout unit="seconds" value="120" />
  </step_metadata>
  
  <intelligence_activation namespace="aai:intelligence" version="2.0">
    <memory_layer name="MEMORY" enabled="true">
      <activation_tasks type="ordered_list">
        <task priority="1" type="pattern_loading">
          <description>Load successful PRP patterns from examples/ directory</description>
          <source_directory>/mnt/c/Users/Brandon/AAI/examples/</source_directory>
          <pattern_filter success_rate="&gt;=70" />
          <b-mad:pattern_compliance enabled="true" />
        </task>
        <task priority="2" type="preference_recall">
          <description>Recall user preferences and team coding styles</description>
          <data_sources>
            <source>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/cache/</source>
            <source>/mnt/c/Users/Brandon/AAI/Documentation/patterns/</source>
          </data_sources>
        </task>
        <task priority="3" type="anti_pattern_identification">
          <description>Identify anti-patterns to avoid (success rate &lt; 70%)</description>
          <filter_criteria success_rate="&lt;70" />
          <avoidance_strategy>strict_exclusion</avoidance_strategy>
        </task>
        <task priority="4" type="context_continuity">
          <description>Context continuity: Maintain patterns across sessions</description>
          <session_persistence enabled="true" />
          <pattern_evolution tracking="enabled" />
        </task>
      </activation_tasks>
    </memory_layer>
    
    <research_layer name="RESEARCH" enabled="true">
      <activation_tasks type="ordered_list">
        <task priority="1" type="api_preparation">
          <description>Prepare Jina API for comprehensive documentation scraping</description>
          <api_config>
            <endpoint>jina_reader</endpoint>
            <rate_limiting enabled="true" />
            <quality_filtering enabled="true" />
          </api_config>
        </task>
        <task priority="2" type="coordination_setup">
          <description>Initialize multi-source research coordination</description>
          <coordination_strategy>parallel_processing</coordination_strategy>
          <source_diversity minimum="3" />
        </task>
        <task priority="3" type="threshold_configuration">
          <description>Set quality thresholds (≥30 pages, ≥95% confidence, official sources priority)</description>
          <quality_thresholds>
            <minimum_pages>30</minimum_pages>
            <confidence_threshold>95</confidence_threshold>
            <official_source_priority weight="1.0" />
          </quality_thresholds>
        </task>
        <task priority="4" type="stream_configuration">
          <description>Configure authority-weighted research streams</description>
          <research_streams>
            <stream name="official" weight="1.0" priority="highest" />
            <stream name="verified_community" weight="0.8" priority="high" />
            <stream name="expert_content" weight="0.6" priority="medium" />
          </research_streams>
        </task>
      </activation_tasks>
    </research_layer>
    
    <reasoning_layer name="REASONING" enabled="true">
      <activation_tasks type="ordered_list">
        <task priority="1" type="framework_activation">
          <description>Activate O1-style step-by-step analysis framework</description>
          <reasoning_framework type="o1_style">
            <step_by_step enabled="true" />
            <chain_of_thought enabled="true" />
            <logical_progression enforced="true" />
          </reasoning_framework>
        </task>
        <task priority="2" type="scoring_configuration">
          <description>Set confidence scoring parameters (85-95% range with rationale)</description>
          <confidence_scoring>
            <minimum_threshold>85</minimum_threshold>
            <maximum_threshold>95</maximum_threshold>
            <rationale_required enabled="true" />
            <scoring_granularity>1</scoring_granularity>
          </confidence_scoring>
        </task>
        <task priority="3" type="decision_tracking">
          <description>Initialize WHY-based decision tracking</description>
          <decision_framework>
            <why_explanations mandatory="true" />
            <rationale_depth level="comprehensive" />
            <decision_audit_trail enabled="true" />
          </decision_framework>
        </task>
        <task priority="4" type="alternative_preparation">
          <description>Prepare alternative approach consideration (minimum 2-3 strategies)</description>
          <alternative_strategies>
            <minimum_count>2</minimum_count>
            <maximum_count>3</maximum_count>
            <comparison_matrix enabled="true" />
            <risk_assessment enabled="true" />
          </alternative_strategies>
        </task>
      </activation_tasks>
    </reasoning_layer>
    
    <hybrid_rag_layer name="HYBRID_RAG" enabled="true">
      <activation_tasks type="ordered_list">
        <task priority="1" type="vector_optimization">
          <description>Prepare vector search optimization for semantic similarity</description>
          <vector_config>
            <similarity_threshold>0.85</similarity_threshold>
            <embedding_model>ada-002</embedding_model>
            <dimension_count>1536</dimension_count>
          </vector_config>
        </task>
        <task priority="2" type="graph_initialization">
          <description>Initialize graph traversal for documentation links</description>
          <graph_config>
            <max_depth>3</max_depth>
            <link_following enabled="true" />
            <circular_reference_detection enabled="true" />
          </graph_config>
        </task>
        <task priority="3" type="synthesis_threshold">
          <description>Set knowledge synthesis confidence threshold (95%)</description>
          <synthesis_config>
            <confidence_threshold>95</confidence_threshold>
            <cross_validation enabled="true" />
            <coherence_checking enabled="true" />
          </synthesis_config>
        </task>
        <task priority="4" type="validation_patterns">
          <description>Configure cross-reference validation patterns</description>
          <validation_config>
            <cross_reference_checking enabled="true" />
            <source_consistency_validation enabled="true" />
            <contradiction_detection enabled="true" />
          </validation_config>
        </task>
      </activation_tasks>
    </hybrid_rag_layer>
    
    <tool_selection_layer name="TOOL_SELECTION" enabled="true">
      <activation_tasks type="ordered_list">
        <task priority="1" type="coordination_initialization">
          <description>Initialize optimal research tool coordination</description>
          <coordination_config>
            <tool_chain_optimization enabled="true" />
            <performance_monitoring enabled="true" />
            <adaptive_selection enabled="true" />
          </coordination_config>
        </task>
        <task priority="2" type="mcp_preparation">
          <description>Prepare MCP orchestration for multi-agent analysis</description>
          <mcp_config>
            <multi_agent_coordination enabled="true" />
            <agent_specialization enabled="true" />
            <parallel_processing enabled="true" />
          </mcp_config>
        </task>
        <task priority="3" type="validation_configuration">
          <description>Configure validation tool selection</description>
          <validation_tools>
            <syntax_validation enabled="true" />
            <schema_validation enabled="true" />
            <b-mad:compliance_validation enabled="true" />
          </validation_tools>
        </task>
        <task priority="4" type="efficiency_optimization">
          <description>Set efficiency optimization for parallel execution</description>
          <optimization_config>
            <parallel_execution enabled="true" max_threads="5" />
            <resource_balancing enabled="true" />
            <performance_tracking enabled="true" />
          </optimization_config>
        </task>
      </activation_tasks>
    </tool_selection_layer>
    
    <foundation_layer name="FOUNDATION" enabled="true">
      <activation_tasks type="ordered_list">
        <task priority="1" type="quality_baseline">
          <description>Establish quality validation baseline (90% minimum)</description>
          <quality_config>
            <minimum_threshold>90</minimum_threshold>
            <baseline_metrics>
              <technical_accuracy>95</technical_accuracy>
              <implementation_clarity>85</implementation_clarity>
              <completeness_score>90</completeness_score>
            </baseline_metrics>
          </quality_config>
        </task>
        <task priority="2" type="structural_framework">
          <description>Initialize structural analysis framework</description>
          <structural_config>
            <architecture_validation enabled="true" />
            <dependency_analysis enabled="true" />
            <integration_assessment enabled="true" />
            <b-mad:structure_compliance enabled="true" />
          </structural_config>
        </task>
        <task priority="3" type="metrics_baseline">
          <description>Set performance metrics baseline</description>
          <metrics_config>
            <execution_time_tracking enabled="true" />
            <resource_utilization_monitoring enabled="true" />
            <success_rate_tracking enabled="true" />
          </metrics_config>
        </task>
        <task priority="4" type="verification_standards">
          <description>Prepare completion verification standards</description>
          <verification_config>
            <completion_criteria>
              <all_tasks_completed>true</all_tasks_completed>
              <quality_gates_passed>true</quality_gates_passed>
              <b-mad:compliance_verified>true</b-mad:compliance_verified>
            </completion_criteria>
          </verification_config>
        </task>
      </activation_tasks>
    </foundation_layer>
  </intelligence_activation>
  
  <instructions namespace="workflow:execution" version="2.0">
    <instruction type="action" priority="1" blocking="false">
      <description>Activate all required intelligence layers with enhanced coordination</description>
      <execution_type>layer_activation</execution_type>
      <coordination_level>enhanced</coordination_level>
      <b-mad:integration_enabled>true</b-mad:integration_enabled>
    </instruction>
    <instruction type="verify" priority="2" blocking="true">
      <description>Each layer confirms readiness and integration points</description>
      <execution_type>readiness_verification</execution_type>
      <verification_criteria>
        <layer_readiness>all</layer_readiness>
        <integration_points_verified>true</integration_points_verified>
        <coordination_established>true</coordination_established>
      </verification_criteria>
    </instruction>
    <instruction type="log" priority="3" blocking="false">
      <description>Intelligence activation status and coordination patterns</description>
      <execution_type>status_logging</execution_type>
      <log_targets>
        <target>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/cache/intelligence_status.json</target>
        <target>/mnt/c/Users/Brandon/AAI/dashboards/status.md</target>
      </log_targets>
    </instruction>
    <instruction type="context" priority="4" blocking="false">
      <description>Prepare for comprehensive PRP generation workflow</description>
      <execution_type>context_preparation</execution_type>
      <workflow_readiness>
        <intelligence_layers_active>true</intelligence_layers_active>
        <b-mad:methodology_loaded>true</b-mad:methodology_loaded>
        <forge:standards_ready>true</forge:standards_ready>
      </workflow_readiness>
    </instruction>
  </instructions>
</step>

<step number="3" name="recall_phase" cognitive_gate="pattern_recognition">
  <step_metadata schema_version="2.0" xml_compliant="true">
    <requires step="intelligence_layer_activation" status="verified" validation="mandatory" />
    <user_interaction type="blocking" timeout="600" approval_required="true" />
    <validation type="user_approval" enforcement="strict" />
    <creates output_type="validated_requirements" namespace="b-mad:requirements" />
    <timeout unit="seconds" value="600" />
  </step_metadata>
  
  <requirements_template namespace="b-mad:requirements" version="2.0">
    <introduction>
      <user_input_reference>{user_input}</user_input_reference>
      <process_description>I'll generate a Supreme PRP with triple-layer intelligence enhancement. Before proceeding with comprehensive research, I need clarification on the following:</process_description>
    </introduction>
    
    <requirement_categories type="ordered_list">
      <category number="1" name="feature_scope" priority="high" b-mad:story_alignment="true">
        <title>Feature Scope</title>
        <question>What specific functionality should be included?</question>
        <clarification_points type="list">
          <point>Core features and components</point>
          <point>Integration points with existing systems</point>
          <point>User interaction patterns and interfaces</point>
        </clarification_points>
      </category>
      
      <category number="2" name="technical_requirements" priority="high" b-mad:architecture_alignment="true">
        <title>Technical Requirements</title>
        <question>Any specific technologies or constraints?</question>
        <clarification_points type="list">
          <point>Preferred technology stack or frameworks</point>
          <point>Performance requirements and constraints</point>
          <point>Security and compliance considerations</point>
        </clarification_points>
      </category>
      
      <category number="3" name="implementation_context" priority="high" aai:integration="required">
        <title>Implementation Context</title>
        <question>How does this connect to existing systems?</question>
        <clarification_points type="list">
          <point>Existing codebase patterns to follow</point>
          <point>Database schema considerations</point>
          <point>API integration requirements</point>
        </clarification_points>
      </category>
      
      <category number="4" name="success_criteria" priority="high" b-mad:acceptance_criteria="required">
        <title>Success Criteria</title>
        <question>How will we know when this is complete?</question>
        <clarification_points type="list">
          <point>Acceptance criteria and testing requirements</point>
          <point>Performance benchmarks</point>
          <point>Quality gates and validation needs</point>
        </clarification_points>
      </category>
      
      <category number="5" name="research_priorities" priority="medium" research:depth="comprehensive">
        <title>Research Priorities</title>
        <question>Are there specific areas that need deep research?</question>
        <clarification_points type="list">
          <point>Official documentation sources to prioritize</point>
          <point>Known complexity areas or potential challenges</point>
          <point>Integration examples or reference implementations</point>
        </clarification_points>
      </category>
    </requirement_categories>
    
    <completion_guidance>
      <instruction>Please provide detailed answers for each area. This will enable me to conduct targeted research (30-100 pages) and generate a comprehensive PRP with 98% implementation success confidence.</instruction>
      <research_scope>
        <minimum_pages>30</minimum_pages>
        <maximum_pages>100</maximum_pages>
        <success_confidence>98</success_confidence>
      </research_scope>
    </completion_guidance>
  </requirements_template>
  
  <approval_gate namespace="b-mad:approval" version="2.0">
    <summary_presentation>
      <introduction>I've gathered the following requirements for your PRP:</introduction>
      
      <requirement_summary type="structured_list">
        <summary_item name="feature_scope">
          <label>Feature Scope</label>
          <placeholder>[SUMMARIZE_SCOPE]</placeholder>
        </summary_item>
        <summary_item name="technical_stack">
          <label>Technical Stack</label>
          <placeholder>[SUMMARIZE_TECH_REQUIREMENTS]</placeholder>
        </summary_item>
        <summary_item name="integration_points">
          <label>Integration Points</label>
          <placeholder>[SUMMARIZE_INTEGRATIONS]</placeholder>
        </summary_item>
        <summary_item name="success_criteria">
          <label>Success Criteria</label>
          <placeholder>[SUMMARIZE_SUCCESS_CRITERIA]</placeholder>
        </summary_item>
        <summary_item name="research_focus">
          <label>Research Focus</label>
          <placeholder>[SUMMARIZE_RESEARCH_PRIORITIES]</placeholder>
        </summary_item>
      </requirement_summary>
    </summary_presentation>
    
    <research_scope_disclosure>
      <scope_description>This scope will require comprehensive research across:</scope_description>
      <research_areas type="list">
        <area priority="high">
          <description>Official documentation (minimum 30 pages)</description>
          <minimum_pages>30</minimum_pages>
          <quality_threshold>95</quality_threshold>
        </area>
        <area priority="high">
          <description>Implementation examples and patterns</description>
          <pattern_analysis enabled="true" />
        </area>
        <area priority="medium">
          <description>Security and best practice considerations</description>
          <security_validation enabled="true" />
        </area>
        <area priority="medium">
          <description>Integration and testing strategies</description>
          <testing_framework_analysis enabled="true" />
        </area>
      </research_areas>
    </research_scope_disclosure>
    
    <approval_request>
      <confirmation_text>Please confirm these requirements are complete and accurate before I begin the research phase.</confirmation_text>
      <approval_instruction>Type "approved" to continue with comprehensive research or provide corrections/additions.</approval_instruction>
      <validation_criteria>
        <user_confirmation required="true" />
        <requirement_completeness threshold="95" />
        <b-mad:story_alignment verified="true" />
      </validation_criteria>
    </approval_request>
  </approval_gate>
  
  <instructions namespace="workflow:execution" version="2.0">
    <instruction type="action" priority="1" blocking="false">
      <description>Gather comprehensive requirements using structured template</description>
      <execution_type>requirement_gathering</execution_type>
      <template_structured>true</template_structured>
      <b-mad:story_integration enabled="true" />
    </instruction>
    <instruction type="wait" priority="2" blocking="true">
      <description>For complete user input and explicit approval</description>
      <execution_type>user_interaction_wait</execution_type>
      <approval_required>true</approval_required>
      <timeout_seconds>600</timeout_seconds>
    </instruction>
    <instruction type="block" priority="3" blocking="true">
      <description>Do not proceed without validated requirements</description>
      <execution_type>validation_gate</execution_type>
      <enforcement>strict</enforcement>
    </instruction>
    <instruction type="verify" priority="4" blocking="true">
      <description>Requirements completeness across all dimensions</description>
      <execution_type>completeness_verification</execution_type>
      <verification_scope>
        <all_categories_covered>true</all_categories_covered>
        <acceptance_criteria_defined>true</acceptance_criteria_defined>
        <b-mad:compliance_validated>true</b-mad:compliance_validated>
      </verification_scope>
    </instruction>
    <instruction type="log" priority="5" blocking="false">
      <description>Record requirements and user confirmation for context</description>
      <execution_type>context_logging</execution_type>
      <log_targets>
        <target>/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/cache/requirements_context.json</target>
        <target>/mnt/c/Users/Brandon/AAI/dashboards/status.md</target>
      </log_targets>
    </instruction>
  </instructions>
</step>

<step number="4" name="coordinate_phase" cognitive_gate="parallel_orchestration" chronos="true">
  <step_metadata>
    <requires>user_requirements_gathering.approved</requires>
    <validation>blocking</validation>
    <creates>research_knowledge_base</creates>
    <timeout>1800_seconds</timeout>
    <quality_gates>
      minimum_pages: 30
      optimal_pages: 50-100
      official_source_percentage: 80%
      research_quality_score: 95%
    </quality_gates>
  </step_metadata>
  
  <research_execution>
    <tri_stream_research>
      <documentation_stream>
        Official documentation with authority scoring
        API references and technical specifications
        Framework guides and best practices
        - Version-specific considerations and migration guides
      </documentation_stream>
      
      <community_stream>
        Stack Overflow solutions and discussions
        GitHub issues and implementation examples
        Expert blogs and technical articles
        Community best practices and lessons learned
      </community_stream>
      
      <security_stream>
        Security advisories and CVE databases
        Security best practices and guidelines
        Compliance requirements and standards
        Vulnerability patterns and mitigation strategies
      </security_stream>
    </tri_stream_research>
    
    <ottomator_research_agent_deployment>
      Import brain/modules/roman_agent_mapper.py and brain/modules/roman_openrouter_bridge.py
      - Deploy general-researcher-agent via spawn_openrouter_agent for primary research coordination (85% confidence)
      - Deploy advanced-web-researcher via spawn_openrouter_agent for comprehensive documentation gathering (89% confidence)
      - Deploy agentic-rag-knowledge-graph via spawn_openrouter_agent for knowledge synthesis (92% confidence)
      - Deploy pydantic-ai-advanced-researcher via spawn_openrouter_agent for advanced analysis (90% confidence)
      
      **RESEARCH AGENTS UTILIZED**:
      general-researcher-agent: ottomator-agents/general-researcher-agent (General research)
      advanced-web-researcher: ottomator-agents/advanced-web-researcher (Web research specialist)
      agentic-rag-knowledge-graph: ottomator-agents/agentic-rag-knowledge-graph (Knowledge synthesis)
      pydantic-ai-advanced-researcher: ottomator-agents/pydantic-ai-advanced-researcher (Advanced research)
    </ottomator_research_agent_deployment>
    
    <jina_api_coordination>
      Coordinate agent research with Jina API for comprehensive scraping
      - Cross-reference agent findings across multiple sources
      Validate information accuracy and recency through agent analysis
      - Build comprehensive knowledge graph via agentic-rag-knowledge-graph
    </jina_api_coordination>
    
    <authority_weighting>
      Official documentation: Weight 1.0
      Verified community examples: Weight 0.8
      Expert blogs and articles: Weight 0.6
      General community content: Weight 0.4
    </authority_weighting>
  </research_execution>
  
  <validation_checks>
    <check name="research_depth">
      <condition>total_pages_researched &gt;= 30</condition>
      <error_template>
        BLOCKING ERROR: Research depth insufficient for quality PRP generation.
        
        Current: {current_pages} pages
        Required: Minimum 30 pages, optimal 50-100 pages
        
        Required Actions:
        1. Continue Jina API scraping to reach minimum threshold
        2. Focus on official documentation sources
        3. Cross-reference findings across sources
        4. Validate research quality score ≥95%
        
        Comprehensive research is critical for 98% implementation success.
      </error_template>
    </check>
    
    <check name="official_source_ratio">
      <condition>official_sources_percentage &gt;= 0.80</condition>
      <error_template>
        BLOCKING ERROR: Insufficient official documentation coverage.
        
        Current: {official_percentage}% official sources
        Required: ≥80% official documentation sources
        
        Required Actions:
        1. Prioritize official documentation and API references
        2. Reduce reliance on community-only sources
        3. Validate source authority and recency
        4. Cross-reference community examples with official docs
      </error_template>
    </check>
    
    <check name="research_quality">
      <condition>research_quality_score &gt;= 0.95</condition>
      <error_template>
        BLOCKING ERROR: Research quality below standards.
        
        Current Quality Score: {quality_score}%
        Required: ≥95% research quality
        
        Required Actions:
        1. Validate information accuracy across sources
        2. Ensure comprehensive coverage of all requirements
        3. Fill identified knowledge gaps
        4. Cross-validate technical details
      </error_template>
    </check>
    
    <check name="knowledge_synthesis">
      <condition>synthesis_confidence &gt;= 0.95</condition>
      <error_template>
        BLOCKING ERROR: Knowledge synthesis confidence insufficient.
        
        Current Confidence: {synthesis_confidence}%
        Required: ≥95% synthesis confidence
        
        Required Actions:
        1. Resolve conflicting information across sources
        2. Validate technical accuracy of synthesized knowledge
        3. Ensure comprehensive understanding of all aspects
        4. Build coherent knowledge graph with clear dependencies
      </error_template>
    </check>
  </validation_checks>
  
  <instructions>
    ACTION: Execute comprehensive tri-stream research with Jina API coordination
    VERIFY: Research depth, quality, and synthesis confidence meet thresholds
    BLOCK: Do not proceed until all research quality gates pass
    LOG: Research progress, sources, and quality metrics
    CONTEXT: Build comprehensive knowledge base for supreme PRP generation
  </instructions>
</step>

<step number="5" name="execute_phase" cognitive_gate="parallel_execution">
  <step_metadata>
    <requires>comprehensive_research_execution.complete</requires>
    <validation>blocking</validation>
    <creates>synthesized_implementation_knowledge</creates>
    <timeout>900_seconds</timeout>
    <confidence_threshold>85%</confidence_threshold>
  </step_metadata>
  
  <synthesis_process>
    <hybrid_rag_analysis>
      Semantic similarity analysis across documentation corpus
      Graph traversal of documentation links and dependencies
      Concept mapping for complex features and integrations
      - Cross-reference validation and consistency checking
    </hybrid_rag_analysis>
    
    <reasoning_chains>
      - O1-style step-by-step analysis of implementation approaches
      - WHY-based rationale for all technical decisions
      - Alternative approach consideration (minimum 2-3 strategies)
      Risk assessment and mitigation strategy development
    </reasoning_chains>
    
    <complexity_aware_planning>
      MVP strategy: Minimum viable implementation with core features
      Enhanced strategy: Full-featured implementation with optimizations
      Future-proof strategy: Extensible implementation with advanced features
      Risk heat maps: Visual complexity and risk assessment for each strategy
    </complexity_aware_planning>
    
    <bias_gap_auditing>
      Source diversity validation and echo chamber detection
      Blind spot identification and missing perspective analysis
      Coverage scoring enforcement (≥90% across all feature aspects)
      Additional research triggers until balance achieved
    </bias_gap_auditing>
  </synthesis_process>
  
  <validation_checks>
    <check name="synthesis_confidence">
      <condition>overall_confidence &gt;= 0.85</condition>
      <error_template>
        BLOCKING ERROR: Knowledge synthesis confidence below threshold.
        
        Current Confidence: {confidence_score}%
        Required: ≥85% synthesis confidence
        
        Required Actions:
        1. Resolve remaining knowledge gaps and uncertainties
        2. Cross-validate conflicting information sources
        3. Strengthen reasoning chains with additional evidence
        4. Ensure comprehensive coverage of all technical aspects
      </error_template>
    </check>
    
    <check name="coverage_completeness">
      <condition>feature_coverage_score &gt;= 0.90</condition>
      <error_template>
        BLOCKING ERROR: Feature coverage insufficient for comprehensive PRP.
        
        Current Coverage: {coverage_score}%
        Required: ≥90% feature aspect coverage
        
        Required Actions:
        1. Identify and research missing feature aspects
        2. Ensure comprehensive coverage of all user requirements
        3. Validate integration and dependency considerations
        4. Complete security and performance analysis
      </error_template>
    </check>
    
    <check name="alternative_strategies">
      <condition>implementation_strategies &gt;= 2</condition>
      <error_template>
        BLOCKING ERROR: Insufficient implementation strategy alternatives.
        
        Current Strategies: {strategy_count}
        Required: Minimum 2-3 alternative approaches
        
        Required Actions:
        1. Develop additional implementation approaches
        2. Analyze trade-offs and risk profiles for each strategy
        3. Provide clear rationale for recommended approach
        4. Include complexity and timeline considerations
      </error_template>
    </check>
  </validation_checks>
  
  <instructions>
    ACTION: Synthesize research into comprehensive implementation knowledge
    VERIFY: Synthesis confidence and coverage meet quality thresholds
    BLOCK: Do not proceed without validated knowledge synthesis
    LOG: Synthesis results, confidence scores, and alternative strategies
    CONTEXT: Prepare validated knowledge for supreme PRP generation
  </instructions>
</step>

<step number="6" name="reflect_phase" cognitive_gate="wisdom_integration">
  <step_metadata>
    <requires>knowledge_synthesis_and_analysis.complete</requires>
    <validation>blocking</validation>
    <creates>supreme_prp_document</creates>
    <timeout>1200_seconds</timeout>
    <quality_threshold>90%</quality_threshold>
  </step_metadata>
  
  <prp_generation_process>
    <smart_prp_dna>
      Extract reusable components from high-scoring PRPs (>85% success rate)
      Apply successful patterns while adapting to current requirements
      Incorporate user style learning and team preferences
      Ensure pattern evolution based on implementation outcomes
    </smart_prp_dna>
    
    <comprehensive_documentation>
      Include all research findings with source references
      Provide detailed code examples and implementation patterns
      Document gotchas, library quirks, and version considerations
      Reference specific documentation URLs and sections
    </comprehensive_documentation>
    
    <multi_strategy_implementation>
      MVP Implementation: Core functionality with minimal complexity
      Enhanced Implementation: Full features with optimizations
      Future-Proof Implementation: Extensible with advanced capabilities
      Risk assessment and timeline estimates for each approach
    </multi_strategy_implementation>
    
    <auto_prerequisite_provisioning>
      - Auto-detect required packages, tools, and dependencies
      Identify missing environment secrets and configuration
      Generate specific setup tasks with time estimates
      Create validation scripts for prerequisite verification
    </auto_prerequisite_provisioning>
    
    <executable_validation_gates>
      Syntax and style validation commands
      Unit and integration test specifications
      Security and performance validation steps
      Deployment and production readiness checks
    </executable_validation_gates>
  </prp_generation_process>
  
  <validation_checks>
    <check name="prp_completeness">
      <condition>prp_completion_score &gt;= 0.90</condition>
      <error_template>
        BLOCKING ERROR: PRP completeness below delivery standards.
        
        Current Completion Score: {completion_score}%
        Required: ≥90% PRP completeness
        
        Required Actions:
        1. Complete all required PRP sections
        2. Ensure comprehensive implementation guidance
        3. Validate all references and examples
        4. Include complete validation and testing strategy
      </error_template>
    </check>
    
    <check name="technical_accuracy">
      <condition>technical_accuracy_score &gt;= 0.95</condition>
      <error_template>
        BLOCKING ERROR: Technical accuracy below standards.
        
        Current Accuracy: {accuracy_score}%
        Required: ≥95% technical accuracy
        
        Required Actions:
        1. Validate all technical details against official documentation
        2. Cross-check code examples and implementation patterns
        3. Verify API usage and integration approaches
        4. Ensure compatibility and version considerations are accurate
      </error_template>
    </check>
    
    <check name="implementation_clarity">
      <condition>implementation_clarity &gt;= 0.85</condition>
      <error_template>
        BLOCKING ERROR: Implementation guidance clarity insufficient.
        
        Current Clarity Score: {clarity_score}%
        Required: ≥85% implementation clarity
        
        Required Actions:
        1. Clarify ambiguous implementation steps
        2. Provide more detailed code examples where needed
        3. Improve task sequencing and dependency explanation
        4. Enhance error handling and troubleshooting guidance
      </error_template>
    </check>
  </validation_checks>
  
  <instructions>
    ACTION: Generate supreme PRP with triple-layer intelligence enhancement
    VERIFY: PRP meets all quality, accuracy, and completeness thresholds
    BLOCK: Do not proceed until PRP quality validation passes
    LOG: PRP generation metrics and quality scores
    CONTEXT: Save PRP to PRPs/ directory with comprehensive context
  </instructions>
</step>

<step number="7" name="readiness_assessment_execution">
  <step_metadata>
    <requires>supreme_prp_generation.complete</requires>
    <validation>blocking</validation>
    <creates>implementation_readiness_report</creates>
    <timeout>300_seconds</timeout>
    <readiness_threshold>85%</readiness_threshold>
  </step_metadata>
  
  <readiness_assessment>
    <infrastructure_gates>
      Verify required services and environments
      Check system resource availability
      Validate network connectivity and access
      Confirm deployment infrastructure readiness
    </infrastructure_gates>
    
    <credential_gates>
      Check required API keys and tokens
      Validate authentication configurations  
      Verify access permissions and scopes
      Confirm security credential availability
    </credential_gates>
    
    <dependency_gates>
      Validate required packages and versions
      Check library compatibility and conflicts
      Verify development tool availability
      Confirm runtime environment setup
    </dependency_gates>
    
    <environment_gates>
      Check configuration file completeness
      Validate environment variable setup
      Verify database connectivity and schema
      Confirm external service integrations
    </environment_gates>
  </readiness_assessment>
  
  <validation_checks>
    <check name="overall_readiness">
      <condition>readiness_score &gt;= 0.85</condition>
      <error_template>
        BLOCKING ERROR: Implementation readiness below threshold.
        
        Current Readiness: {readiness_score}%
        Required: ≥85% implementation readiness
        
        Critical Blockers:
        {blocker_list}
        
        Required Actions:
        1. Address all critical readiness blockers
        2. Fix credential and configuration issues
        3. Resolve dependency conflicts and missing packages
        4. Verify all environment prerequisites
        
        Time to Fix: ~{estimated_fix_time} minutes
      </error_template>
    </check>
    
    <check name="critical_blockers">
      <condition>critical_blocker_count == 0</condition>
      <error_template>
        BLOCKING ERROR: Critical implementation blockers detected.
        
        Critical Blockers: {critical_blocker_count}
        High Priority Blockers: {high_priority_count}
        
        Immediate Actions Required:
        {critical_blocker_actions}
        
        Implementation cannot proceed until all critical blockers are resolved.
      </error_template>
    </check>
  </validation_checks>
  
  <instructions>
    ACTION: Execute comprehensive implementation readiness assessment
    VERIFY: Readiness score meets threshold and no critical blockers exist
    BLOCK: Do not complete until readiness assessment passes
    LOG: Readiness assessment results and blocker resolution guidance
    CONTEXT: Provide clear action items for user to resolve any issues
  </instructions>
</step>

<step number="8" name="completion_and_dashboard_update">
  <step_metadata>
    <requires>readiness_assessment_execution.complete</requires>
    <validation>blocking</validation>
    <creates>completion_status</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <completion_process>
    <prp_finalization>
      Save final PRP to PRPs/ directory with proper naming
      Generate PRP summary and key metrics
      Create implementation confidence score
      Document research sources and validation results
    </prp_finalization>
    
    <dashboard_integration>
      Update /mnt/c/Users/Brandon/AAI/dashboards/status.md
      Log PRP generation completion with timestamp
      Record quality scores and readiness assessment
      Update system status and next steps guidance
    </dashboard_integration>
    
    <success_tracking>
      Log successful pattern applications for future learning
      Update PRP DNA repository with successful components
      Record user preferences and style adaptations
      Capture lessons learned for continuous improvement
    </success_tracking>
    
    <user_handoff>
      Present PRP location and summary
      Provide readiness assessment results
      Offer clear next steps for implementation
      Ensure smooth transition to implementation phase
    </user_handoff>
  </completion_process>
  
  <validation_checks>
    <check name="prp_saved">
      <condition>prp_file_exists AND prp_file_valid</condition>
      <error_template>
        BLOCKING ERROR: PRP file not properly saved.
        
        Required Actions:
        1. Verify PRPs/ directory exists and is writable
        2. Save PRP with proper filename and format
        3. Validate file contents and structure
        4. Confirm file accessibility for future reference
      </error_template>
    </check>
    
    <check name="dashboard_updated">
      <condition>dashboard_last_update &lt; 60_seconds</condition>
      <error_template>
        BLOCKING ERROR: Dashboard update failed.
        
        Required Actions:
        1. Update /mnt/c/Users/Brandon/AAI/dashboards/status.md
        2. Log PRP generation completion with results
        3. Record quality metrics and readiness score
        4. Ensure dashboard reflects current system state
      </error_template>
    </check>
    
    <check name="completion_logged">
      <condition>execution_state_updated AND metrics_recorded</condition>
      <error_template>
        BLOCKING ERROR: Completion tracking failed.
        
        Required Actions:
        1. Log execution completion in system state
        2. Record quality metrics and performance data
        3. Update success tracking for pattern learning
        4. Ensure completion is properly documented
      </error_template>
    </check>
  </validation_checks>
  
  <instructions>
    ACTION: Complete PRP generation with comprehensive finalization
    VERIFY: All completion requirements met and properly documented
    BLOCK: Do not finish until all validation checks pass
    LOG: Final completion status and handoff information
    CONTEXT: Provide user with clear next steps and implementation guidance
  </instructions>
</step>

</process_flow>

<success_criteria>
  <system_level>
    All system prerequisites validated and confirmed
    Intelligence layers activated with proper coordination
    Standards integration successful and validated
    Roman execution controller properly initialized
  </system_level>
  
  <research_level>
    - Comprehensive research completed (30-100 pages minimum)
    Research quality score ≥95% with official source priority
    Knowledge synthesis confidence ≥85%
    - Multi-strategy implementation approaches developed
  </research_level>
  
  <prp_level>
    PRP completion score ≥90% with all sections complete
    Technical accuracy ≥95% validated against sources
    Implementation clarity ≥85% for smooth execution
    Executable validation gates properly defined
  </prp_level>
  
  <readiness_level>
    Implementation readiness ≥85% with blocker resolution
    Critical blockers eliminated before completion
    Clear action items provided for any remaining issues
    User handoff completed with next steps guidance
  </readiness_level>
  
  <quality_level>
    - Triple-layer intelligence enhancement successfully applied
    Creative cortex innovations integrated throughout
    Supreme PRP scoring ≥10/12 for maximum confidence
    - 98% implementation success probability achieved
  </quality_level>
</success_criteria>

<error_recovery>
  <system_failures>
    Retry system initialization up to 3 times
    Fall back to essential system components if needed
    Request manual intervention if critical failures persist
    Maintain execution state for recovery continuation
  </system_failures>
  
  <research_failures>
    Retry failed research sources with alternative approaches
    Use cached research data if network issues occur
    Adjust quality thresholds if official sources unavailable
    Provide warnings but continue if minimum standards met
  </research_failures>
  
  <quality_failures>
    Iterative improvement until quality thresholds met
    User notification of quality issues with specific actions
    Alternative approach generation if current approach fails
    Clear escalation path for unresolvable quality issues
  </quality_failures>
  
  <completion_failures>
    Retry file operations with permission and space checks
    Alternative save locations if primary location unavailable
    Manual completion steps if automated processes fail
    Comprehensive error logging for troubleshooting
  </completion_failures>
</error_recovery>
</roman_instruction>

</prp_generation_instructions>