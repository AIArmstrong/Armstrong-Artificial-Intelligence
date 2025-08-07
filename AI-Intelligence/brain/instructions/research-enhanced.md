# Research Command - Roman Framework v3.5 XML Instructions

## Enhanced Instructions XML Template

```xml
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
    <command>/research</command>
    <command_id>roman.research.v3.5</command_id>
    <cognitive_mode>aware_determinism</cognitive_mode>
    <reflex_key>command/research/cognitive_thread</reflex_key>
    <chronos_coordination>enabled</chronos_coordination>
    <token_optimization>superclaude</token_optimization>
    <pre_task_awareness>smart</pre_task_awareness>
  </ai_meta>
  
  <aware_determinism_flow>
    <phase name="prepare" cognitive_gate="pre_task_awareness">
      <claude_md_check required="true" />
      <active_learning_check location="/AI-Intelligence/brain/workflows/feedback-learning.md" 
                           search_pattern="research|command/research" />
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
      <symbols>→ ⇒ ✅ ❌ ⚡ ‖ &amp;</symbols>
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
        <search_pattern>research|command/research</search_pattern>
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

  <workflow>
    <step name="command_initialization" priority="critical" phase="prepare">
      <blocking_validation>
        <validate>command_structure_integrity</validate>
        <validate>roman_system_status</validate>
        <validate>aai_almanac_availability</validate>
        <validate>athenaeum_repository_access</validate>
        <threshold>95</threshold>
      </blocking_validation>
      
      <execution>
        <hook_trigger event="research_command_started" />
        <load_configurations>
          <config_source>brain/configs/research-validation-gates.md</config_source>
          <config_source>brain/standards/solution-templates/bmad-research-workflow-framework.md</config_source>
        </load_configurations>
        <initialize_logging target="brain/logs/roman_execution_research.log" />
        <initialize_lincoln_framework>
          <preparation_weight>75</preparation_weight>
          <execution_weight>20</execution_weight>
          <refinement_weight>5</refinement_weight>
        </initialize_lincoln_framework>
      </execution>
    </step>

    <step name="research_objective_gathering" priority="high" phase="prepare" effort_allocation="15%">
      <instructions>
        Parse research objective from user input or initiate interactive elicitation using B-MAD methodology patterns with Lincoln's Axe Sharpening emphasis:
        - Extract primary research questions with measurable success criteria
        - Identify research scope and depth requirements (30-100 pages standard)
        - Determine confidence threshold (70-95% range, default 85%)
        - Check for special flags (--interactive, --existing-check, --athenaeum-priority)
        - Establish clear boundaries and non-goals
      </instructions>
      
      <blocking_validation>
        <validate>research_objective_clarity</validate>
        <validate>scope_feasibility_assessment</validate>
        <validate>success_metrics_definition</validate>
        <threshold>85</threshold>
      </blocking_validation>
      
      <execution>
        <function_call>
          <module>intelligence_layer.research_orchestrator</module>
          <function>parse_research_objective</function>
          <parameters>
            <user_input>{user_command_args}</user_input>
            <interaction_mode>{interactive_flag}</interaction_mode>
            <lincoln_preparation>true</lincoln_preparation>
          </parameters>
        </function_call>
        
        <conditional logic="if interactive_mode">
          <bmad_elicitation>
            <elicitation_questions>
              - "What specific research questions need definitive answers?"
              - "What decisions will this research directly inform?"
              - "What confidence level do you require (70-95%)?"
              - "Should we check for existing AAI solutions first?"
              - "What are the boundaries of this research (what's out of scope)?"
              - "How will we measure success of this research?"
            </elicitation_questions>
          </bmad_elicitation>
        </conditional>
        
        <hook_trigger event="research_objective_defined" data="{research_objective}" />
      </execution>
    </step>

    <step name="lincoln_axe_sharpening_phase_1" priority="critical" phase="validate" effort_allocation="35%">
      <instructions>
        Implement Lincoln's Axe Sharpening methodology with 4-gate validation system for comprehensive preparation:
        - Gate 1: Context Clarity - Ensure complete understanding of research domain
        - Gate 2: Resource Readiness - Validate all tools and sources are accessible
        - Gate 3: Methodology Precision - Document exact research approach
        - Gate 4: Risk Mitigation - Identify and plan for potential blockers
      </instructions>
      
      <lincoln_gates>
        <gate number="1" name="context_clarity" minimum_score="85">
          <validation_checklist>
            <item>Research topic precisely defined with clear boundaries</item>
            <item>Success criteria measurable and documented</item>
            <item>Scope boundaries established and validated</item>
            <item>Dependencies identified and accessibility confirmed</item>
            <item>Domain expertise requirements assessed</item>
          </validation_checklist>
          <failure_protocol>
            <agent_coordination target="athena">
              <task>Provide strategic clarity on research objectives</task>
              <expected_output>Refined research scope with measurable criteria</expected_output>
            </agent_coordination>
          </failure_protocol>
        </gate>
        
        <gate number="2" name="resource_readiness" minimum_score="85">
          <validation_checklist>
            <item>MCP servers configured (Artemis, Exa, REF, Context7, JINA)</item>
            <item>Knowledge sources validated and accessible</item>
            <item>Similar patterns reviewed from problem-echoes.yaml</item>
            <item>Tool coordination strategy documented</item>
            <item>Athenaeum repository structure prepared</item>
          </validation_checklist>
          <failure_protocol>
            <agent_coordination target="hephaestus">
              <task>Configure and validate MCP server infrastructure</task>
              <expected_output>Fully operational research infrastructure</expected_output>
            </agent_coordination>
          </failure_protocol>
        </gate>
        
        <gate number="3" name="methodology_precision" minimum_score="85">
          <validation_checklist>
            <item>Research approach documented with step-by-step plan</item>
            <item>Evidence standards defined with quality thresholds</item>
            <item>Quality metrics established for validation</item>
            <item>Alternative strategies considered and documented</item>
            <item>Knowledge capture workflow specified</item>
          </validation_checklist>
          <failure_protocol>
            <agent_coordination target="artemis">
              <task>Design comprehensive research methodology</task>
              <expected_output>Detailed research execution plan</expected_output>
            </agent_coordination>
          </failure_protocol>
        </gate>
        
        <gate number="4" name="risk_mitigation" minimum_score="85">
          <validation_checklist>
            <item>Potential blockers identified with probability assessment</item>
            <item>Contingency plans created for high-risk areas</item>
            <item>Failure detection mechanisms active</item>
            <item>Learning capture configured for continuous improvement</item>
            <item>Agent coordination protocols established</item>
          </validation_checklist>
          <failure_protocol>
            <agent_coordination target="apollo">
              <task>Design elegant risk mitigation strategies</task>
              <expected_output>Comprehensive risk management plan</expected_output>
            </agent_coordination>
          </failure_protocol>
        </gate>
      </lincoln_gates>
      
      <execution>
        <function_call>
          <module>intelligence_layer.lincoln_preparation_validator</module>
          <function>validate_axe_sharpening</function>
          <parameters>
            <gates>{lincoln_gates}</gates>
            <minimum_aggregate_score>85</minimum_aggregate_score>
          </parameters>
        </function_call>
        
        <conditional logic="if any_gate_failed">
          <agent_orchestration>
            <coordinate_recovery>{failure_protocols}</coordinate_recovery>
            <revalidate_gates>true</revalidate_gates>
            <maximum_attempts>2</maximum_attempts>
          </agent_orchestration>
        </conditional>
        
        <hook_trigger event="lincoln_preparation_completed" data="{gate_scores}" />
      </execution>
    </step>

    <step name="existing_solution_analysis" priority="high" phase="recall" effort_allocation="10%">
      <instructions>
        Check AAI-SYSTEM-ALMANAC.yaml and Athenaeum repository for existing solutions to prevent duplication:
        - Search almanac for related keywords and categories
        - Query Athenaeum semantic search for similar research
        - Analyze existing modules and documentation
        - Assess solution gaps and enhancement opportunities
        - Generate existing solution synthesis report
      </instructions>
      
      <execution>
        <function_call>
          <module>intelligence_layer.research_orchestrator</module>
          <function>check_existing_solutions</function>
          <parameters>
            <almanac_path>Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml</almanac_path>
            <athenaeum_path>Athenaeum/</athenaeum_path>
            <research_keywords>{extracted_keywords}</research_keywords>
            <similarity_threshold>75</similarity_threshold>
            <semantic_search>true</semantic_search>
          </parameters>
        </function_call>
        
        <athenaeum_output>
          <directory>Athenaeum/Active-Investigations/Current-Research/{research_topic}/01-initiation/</directory>
          <files>
            <file>existing-solutions-analysis.md</file>
            <file>solution-gaps-identified.md</file>
            <file>enhancement-opportunities.md</file>
          </files>
        </athenaeum_output>
        
        <hook_trigger event="existing_solutions_analyzed" data="{existing_solutions}" />
      </execution>
    </step>

    <step name="lincoln_axe_sharpening_phase_2" priority="high" phase="coordinate" effort_allocation="15%">
      <instructions>
        Final preparation validation before research execution:
        - Validate all 4 gates maintain 85%+ scores
        - Confirm research methodology is executable
        - Verify resource allocation is optimal
        - Document preparation completion status
      </instructions>
      
      <blocking_validation>
        <validate>all_gates_passing</validate>
        <validate>methodology_executable</validate>
        <validate>resources_allocated</validate>
        <threshold>85</threshold>
      </blocking_validation>
      
      <execution>
        <preparation_summary>
          <total_preparation_effort>{calculated_percentage}</total_preparation_effort>
          <gate_scores>{individual_gate_scores}</gate_scores>
          <readiness_assessment>{overall_readiness}</readiness_assessment>
        </preparation_summary>
        
        <hook_trigger event="preparation_phase_completed" data="{preparation_summary}" />
      </execution>
    </step>

    <step name="mcp_research_coordination" priority="critical" phase="execute" effort_allocation="20%">
      <instructions>
        Execute research with Lincoln's "sharp strike" - efficient and precise execution leveraging comprehensive preparation:
        - Deploy multi-agent coordination for parallel processing
        - Activate specialized MCP servers based on research domain
        - Implement 30-100 page documentation scraping
        - Maintain real-time quality validation
      </instructions>
      
      <blocking_validation>
        <validate>preparation_phase_completed</validate>
        <validate>mcp_server_availability</validate>
        <validate>agent_coordination_ready</validate>
        <threshold>90</threshold>
      </blocking_validation>
      
      <execution>
        <mcp_coordination>
          <agent_deployment>
            <agent type="artemis" priority="primary">
              <task>lead_research_orchestration</task>
              <parameters>
                <research_objective>{research_objective}</research_objective>
                <depth_requirement>{research_depth}</depth_requirement>
                <official_docs_priority>true</official_docs_priority>
                <athenaeum_integration>true</athenaeum_integration>
              </parameters>
            </agent>
            
            <agent type="apollo" priority="secondary">
              <task>design_knowledge_architecture</task>
              <parameters>
                <athenaeum_structure>optimized</athenaeum_structure>
                <aesthetic_excellence>true</aesthetic_excellence>
              </parameters>
            </agent>
            
            <agent type="hephaestus" priority="validation">
              <task>enforce_quality_gates</task>
              <parameters>
                <bmad_compliance>mandatory</bmad_compliance>
                <forge_standards>true</forge_standards>
              </parameters>
            </agent>
          </agent_deployment>
          
          <mcp_server_activation>
            <server name="Context7" purpose="internal_documentation_patterns" />
            <server name="REF" purpose="external_documentation_patterns" />
            <server name="JINA" purpose="web_scraping_research" />
            <server name="EXA" purpose="enhanced_search_capabilities" />
            <server name="Sequential" purpose="complex_reasoning_chains" />
          </mcp_server_activation>
          
          <parallel_execution max_concurrent="5" />
        </mcp_coordination>
        
        <documentation_scraping>
          <source_prioritization>
            <priority_1>official_documentation</priority_1>
            <priority_2>academic_research</priority_2>
            <priority_3>technical_specifications</priority_3>
          </source_prioritization>
          
          <scraping_parameters>
            <page_limit_min>30</page_limit_min>
            <page_limit_max>100</page_limit_max>
            <content_quality_threshold>85</content_quality_threshold>
            <source_authority_weighting>true</source_authority_weighting>
          </scraping_parameters>
          
          <athenaeum_storage>
            <directory>Athenaeum/Active-Investigations/Current-Research/{research_topic}/02-raw-data/</directory>
            <metadata_tracking>comprehensive</metadata_tracking>
            <source_attribution>complete</source_attribution>
          </athenaeum_storage>
        </documentation_scraping>
        
        <hook_trigger event="research_execution_completed" data="{execution_metrics}" />
      </execution>
    </step>

    <step name="epistemological_validation" priority="critical" phase="execute" effort_allocation="included">
      <instructions>
        Apply AAI's epistemological framework for knowledge validation during execution:
        - Evaluate "how we know what we know" for each finding
        - Assess source reliability and authority in real-time
        - Generate confidence scores (70-95% range)
        - Document validation rationale for Athenaeum
      </instructions>
      
      <blocking_validation>
        <validate>minimum_confidence_threshold</validate>
        <validate>source_authority_verification</validate>
        <validate>epistemological_coherence</validate>
        <threshold>{confidence_threshold}</threshold>
      </blocking_validation>
      
      <execution>
        <epistemological_analysis>
          <confidence_scoring>
            <algorithm>weighted_source_authority</algorithm>
            <factors>
              <factor name="source_authority" weight="30" />
              <factor name="cross_reference_validation" weight="25" />
              <factor name="implementation_feasibility" weight="20" />
              <factor name="consistency_check" weight="15" />
              <factor name="freshness_relevance" weight="10" />
            </factors>
          </confidence_scoring>
          
          <validation_questions>
            <question>How do we know this information is accurate?</question>
            <question>What underlying principles validate this knowledge?</question>
            <question>Is there a more reliable approach to this problem?</question>
            <question>What are the confidence limits of our conclusions?</question>
          </validation_questions>
          
          <athenaeum_output>
            <directory>Athenaeum/Active-Investigations/Current-Research/{research_topic}/03-analysis/</directory>
            <files>
              <file>epistemological-validation.md</file>
              <file>confidence-scores.yaml</file>
              <file>validation-rationale.md</file>
              <file>limitations-acknowledged.md</file>
            </files>
          </athenaeum_output>
        </epistemological_analysis>
        
        <hook_trigger event="epistemological_validation_completed" data="{confidence_assessment}" />
      </execution>
    </step>

    <step name="synthesis_and_framework_generation" priority="high" phase="reflect" effort_allocation="3%">
      <instructions>
        Generate comprehensive research synthesis with framework summary output:
        - Apply B-MAD methodology for structured synthesis
        - Create research framework summary (NOT PRP mapping)
        - Extract reusable patterns and insights
        - Generate actionable recommendations
        - Prepare Athenaeum-compliant documentation
      </instructions>
      
      <execution>
        <research_synthesis>
          <framework_summary_template>
            <sections>
              <section name="executive_summary" priority="critical">
                <content>High-level findings and key insights</content>
              </section>
              <section name="research_methodology" priority="high">
                <content>Approach taken and validation methods</content>
              </section>
              <section name="comprehensive_findings" priority="critical">
                <content>Detailed analysis with evidence</content>
              </section>
              <section name="confidence_assessment" priority="critical">
                <content>Epistemological validation results</content>
              </section>
              <section name="actionable_insights" priority="high">
                <content>Practical recommendations and next steps</content>
              </section>
              <section name="pattern_extraction" priority="medium">
                <content>Reusable patterns and templates</content>
              </section>
              <section name="knowledge_preservation" priority="high">
                <content>Athenaeum integration and semantic links</content>
              </section>
            </sections>
          </framework_summary_template>
          
          <pattern_extraction>
            <minimum_patterns>3</minimum_patterns>
            <pattern_types>
              <type>technical_solutions</type>
              <type>methodology_patterns</type>
              <type>integration_approaches</type>
              <type>breakthrough_protocols</type>
            </pattern_types>
          </pattern_extraction>
          
          <athenaeum_output>
            <directory>Athenaeum/Active-Investigations/Current-Research/{research_topic}/04-synthesis/</directory>
            <files>
              <file>research-framework-summary.md</file>
              <file>actionable-insights.md</file>
              <file>extracted-patterns.yaml</file>
              <file>implementation-guidance.md</file>
            </files>
          </athenaeum_output>
        </research_synthesis>
        
        <hook_trigger event="synthesis_completed" data="{synthesis_results}" />
      </execution>
    </step>

    <step name="athenaeum_knowledge_preservation" priority="critical" phase="reflect" effort_allocation="2%">
      <instructions>
        Complete Athenaeum repository integration with semantic linking:
        - Organize all research artifacts in proper structure
        - Create semantic connections to existing knowledge
        - Generate navigation indexes and metadata
        - Ensure knowledge graph integration
        - Validate repository compliance
      </instructions>
      
      <execution>
        <athenaeum_integration>
          <repository_structure>
            <base_path>Athenaeum/Active-Investigations/Current-Research/{research_topic}/</base_path>
            <subdirectories>
              <dir name="01-initiation" content="Research planning and existing solutions" />
              <dir name="02-raw-data" content="Source documentation and evidence" />
              <dir name="03-analysis" content="Validation and confidence assessments" />
              <dir name="04-synthesis" content="Framework summary and insights" />
              <dir name="05-patterns" content="Extracted patterns and templates" />
            </subdirectories>
          </repository_structure>
          
          <semantic_linking>
            <knowledge_graph_integration>true</knowledge_graph_integration>
            <cross_domain_connections>automated</cross_domain_connections>
            <pattern_relationships>mapped</pattern_relationships>
            <future_research_links>established</future_research_links>
          </semantic_linking>
          
          <metadata_generation>
            <navigation_index>MASTER_INDEX.md</navigation_index>
            <search_optimization>enabled</search_optimization>
            <version_control>tracked</version_control>
            <quality_metrics>documented</quality_metrics>
          </metadata_generation>
        </athenaeum_integration>
        
        <hook_trigger event="athenaeum_preservation_completed" data="{preservation_status}" />
      </execution>
    </step>

    <step name="quality_validation_final" priority="critical" phase="reflect" effort_allocation="included">
      <instructions>
        Perform final quality validation with Lincoln methodology verification:
        - Validate effort distribution (75/20/5)
        - Verify all 4 gates maintained 85%+ scores
        - Confirm research depth requirements met
        - Check Athenaeum compliance
        - Generate success metrics report
      </instructions>
      
      <blocking_validation>
        <validate>lincoln_effort_distribution</validate>
        <validate>gate_scores_maintained</validate>
        <validate>research_depth_achieved</validate>
        <validate>athenaeum_compliance</validate>
        <validate>confidence_thresholds_met</validate>
        <threshold>95</threshold>
      </blocking_validation>
      
      <execution>
        <quality_assessment>
          <lincoln_validation>
            <preparation_effort>{actual_prep_percentage}</preparation_effort>
            <execution_effort>{actual_exec_percentage}</execution_effort>
            <refinement_effort>{actual_refine_percentage}</refinement_effort>
            <gate_final_scores>{all_gate_scores}</gate_final_scores>
          </lincoln_validation>
          
          <metrics_calculation>
            <metric name="research_depth_achieved">{pages_analyzed}</metric>
            <metric name="confidence_score_average">{average_confidence}</metric>
            <metric name="patterns_extracted">{pattern_count}</metric>
            <metric name="athenaeum_compliance">{compliance_score}</metric>
            <metric name="agent_coordination_efficiency">{coordination_metrics}</metric>
          </metrics_calculation>
          
          <success_criteria_validation>
            <criterion>lincoln_methodology_adherence</criterion>
            <criterion>minimum_research_depth_30_pages</criterion>
            <criterion>confidence_threshold_achievement</criterion>
            <criterion>athenaeum_integration_complete</criterion>
            <criterion>framework_summary_generated</criterion>
          </success_criteria_validation>
          
          <final_reporting>
            <success_summary>
              <research_topic>{topic}</research_topic>
              <total_pages_analyzed>{pages}</total_pages_analyzed>
              <confidence_score>{score}</confidence_score>
              <patterns_captured>{patterns}</patterns_captured>
              <athenaeum_location>{path}</athenaeum_location>
              <execution_time>{time}</execution_time>
            </success_summary>
          </final_reporting>
        </quality_assessment>
        
        <hook_trigger event="research_command_completed" data="{final_results}" />
      </execution>
    </step>
  </workflow>

  <error_handling>
    <agent_coordination_protocols>
      <protocol trigger="validation_failure">
        <coordinate_agent>hephaestus</coordinate_agent>
        <task>Diagnose and resolve validation issues</task>
        <escalation_path>athena</escalation_path>
      </protocol>
      
      <protocol trigger="mcp_server_failure">
        <coordinate_agent>artemis</coordinate_agent>
        <task>Activate alternative research pathways</task>
        <fallback_servers>configured</fallback_servers>
      </protocol>
      
      <protocol trigger="confidence_threshold_failure">
        <coordinate_agent>athena</coordinate_agent>
        <task>Strategic intervention for quality improvement</task>
        <quality_enhancement>true</quality_enhancement>
      </protocol>
      
      <protocol trigger="athenaeum_integration_failure">
        <coordinate_agent>apollo</coordinate_agent>
        <task>Redesign knowledge architecture</task>
        <repository_optimization>true</repository_optimization>
      </protocol>
    </agent_coordination_protocols>
    
    <recovery_strategies>
      <strategy name="preparation_recovery">
        <description>Re-engage Lincoln preparation with agent support</description>
        <max_attempts>2</max_attempts>
      </strategy>
      <strategy name="execution_recovery">
        <description>Adjust research scope while maintaining quality</description>
        <minimum_pages>20</minimum_pages>
      </strategy>
      <strategy name="synthesis_recovery">
        <description>Simplified framework with core insights preserved</description>
        <priority_sections>maintained</priority_sections>
      </strategy>
    </recovery_strategies>
  </error_handling>

  <integration_hooks>
    <pre_execution>
      <hook name="research_command_validation" />
      <hook name="lincoln_framework_initialization" />
      <hook name="athenaeum_structure_preparation" />
    </pre_execution>
    
    <during_execution>
      <hook name="real_time_quality_monitoring" />
      <hook name="agent_coordination_tracking" />
      <hook name="confidence_score_updates" />
    </during_execution>
    
    <post_execution>
      <hook name="almanac_auto_update" />
      <hook name="athenaeum_indexing" />
      <hook name="pattern_repository_update" />
      <hook name="learning_system_feed" />
    </post_execution>
    
    <error_hooks>
      <hook name="agent_coordination_logger" />
      <hook name="failure_pattern_capture" />
      <hook name="recovery_success_tracker" />
    </error_hooks>
  </integration_hooks>
</roman_instruction>
```

## Supporting Configuration References

- **Lincoln Framework**: `brain/standards/solution-templates/bmad-research-workflow-framework.md`
- **Validation Gates**: `brain/configs/research-validation-gates.md`
- **Athenaeum Standards**: `Athenaeum/README.md`
- **Agent Coordination**: `brain/standards/hephaestus-forge/bmad-integration-modules.md`
- **Research Orchestrator**: `brain/modules/intelligence_layer/research_orchestrator.py`

## Key Enhancements Implemented

### 1. Lincoln's Axe Sharpening Integration (75/20/5)
- **Preparation Phase**: 75% effort with 4-gate validation system
- **Execution Phase**: 20% efficient strike with parallel processing
- **Refinement Phase**: 5% final polish and knowledge preservation
- **Gate Minimum Scores**: 85% required for progression

### 2. Athenaeum Repository Structure
- Complete integration with new repository system
- Structured output in `/Athenaeum/Active-Investigations/Current-Research/`
- Semantic linking and knowledge graph integration
- Comprehensive metadata and navigation indexes

### 3. Agent-Based Error Handling
- Removed fallback strategies in favor of agent coordination
- Each error type routes to appropriate specialist agent
- Multi-agent recovery protocols with clear escalation paths
- Maximum 2 attempts before strategic intervention

### 4. Framework Summary Output
- Replaced PRP mapping with research framework summary
- Focus on comprehensive documentation and insights
- Pattern extraction for future reuse
- Clear structure without innovation pipeline

### 5. Quality Validation Enhancement
- Real-time monitoring during execution
- Comprehensive final validation with Lincoln metrics
- Athenaeum compliance checking
- Success metric reporting with clear KPIs