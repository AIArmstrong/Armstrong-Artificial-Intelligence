# Research Command - XML Instructions

## Roman Command System Integration

```xml
<roman_command>
  <command_name>research</command_name>
  <command_type>orchestration</command_type>
  <enhancement_level>supreme</enhancement_level>
  <priority>high</priority>
  
  <workflow>
    <step name="command_initialization" priority="critical">
      <blocking_validation>
        <validate>command_structure_integrity</validate>
        <validate>roman_system_status</validate>
        <validate>aai_almanac_availability</validate>
        <threshold>95</threshold>
      </blocking_validation>
      
      <execution>
        <hook_trigger event="research_command_started" />
        <load_configurations>
          <config_source>brain/configs/research-validation-gates.md</config_source>
          <config_source>brain/configs/research-error-templates.md</config_source>
        </load_configurations>
        <initialize_logging target="brain/logs/roman_execution_research.log" />
      </execution>
    </step>

    <step name="research_objective_gathering" priority="high">
      <instructions>
        Parse research objective from user input or initiate interactive elicitation using B-MAD methodology patterns:
        - Extract primary research questions
        - Identify research scope and depth requirements (30-100 pages default)
        - Determine confidence threshold (70-95% range, default 85%)
        - Check for special flags (--interactive, --existing-check, --prp-ready)
      </instructions>
      
      <blocking_validation>
        <validate>research_objective_clarity</validate>
        <validate>scope_feasibility_assessment</validate>
        <threshold>80</threshold>
      </blocking_validation>
      
      <execution>
        <function_call>
          <module>intelligence_layer.research_orchestrator</module>
          <function>parse_research_objective</function>
          <parameters>
            <user_input>{user_command_args}</user_input>
            <interaction_mode>{interactive_flag}</interaction_mode>
          </parameters>
        </function_call>
        
        <conditional logic="if interactive_mode">
          <bmad_elicitation>
            <elicitation_questions>
              - "What specific research questions need answers?"
              - "What decisions will this research inform?"
              - "What confidence level do you require (70-95%)?"
              - "Should we check for existing AAI solutions first?"
              - "Do you need PRP integration readiness?"
            </elicitation_questions>
          </bmad_elicitation>
        </conditional>
        
        <hook_trigger event="research_objective_defined" data="{research_objective}" />
      </execution>
    </step>

    <step name="existing_solution_analysis" priority="high">
      <instructions>
        Check AAI-SYSTEM-ALMANAC.yaml for existing solutions to prevent duplication:
        - Search almanac for related keywords and categories
        - Analyze existing modules and documentation
        - Assess solution gaps and enhancement opportunities
        - Generate existing solution report
      </instructions>
      
      <execution>
        <function_call>
          <module>intelligence_layer.research_orchestrator</module>
          <function>check_existing_solutions</function>
          <parameters>
            <almanac_path>Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml</almanac_path>
            <research_keywords>{extracted_keywords}</research_keywords>
            <similarity_threshold>75</similarity_threshold>
          </parameters>
        </function_call>
        
        <output_generation>
          <directory>Research/{research_topic}/existing-solutions/</directory>
          <files>
            <file>almanac-analysis.md</file>
            <file>solution-gaps.md</file>
            <file>enhancement-opportunities.md</file>
          </files>
        </output_generation>
        
        <hook_trigger event="existing_solutions_analyzed" data="{existing_solutions}" />
      </execution>
    </step>

    <step name="mcp_research_coordination" priority="critical">
      <instructions>
        Coordinate multiple MCP servers and research agents for comprehensive documentation analysis:
        - Deploy general-purpose agents for broad research
        - Activate specialized Context7 and REF servers for documentation
        - Use JINA and EXA for web scraping (30-100 pages)
        - Implement parallel processing for efficiency
      </instructions>
      
      <blocking_validation>
        <validate>mcp_server_availability</validate>
        <validate>research_agent_readiness</validate>
        <validate>documentation_source_accessibility</validate>
        <threshold>90</threshold>
      </blocking_validation>
      
      <execution>
        <mcp_coordination>
          <agent_deployment>
            <agent type="general-purpose" priority="primary">
              <task>comprehensive_research_analysis</task>
              <parameters>
                <research_objective>{research_objective}</research_objective>
                <depth_requirement>{research_depth}</depth_requirement>
                <official_docs_priority>true</official_docs_priority>
              </parameters>
            </agent>
            
            <agent type="context-manager" priority="secondary">
              <task>documentation_synthesis</task>
              <parameters>
                <context_preservation>cross_session</context_preservation>
                <knowledge_integration>true</knowledge_integration>
              </parameters>
            </agent>
          </agent_deployment>
          
          <mcp_server_activation>
            <server name="Context7" purpose="internal_documentation_patterns" />
            <server name="REF" purpose="external_documentation_patterns" />
            <server name="JINA" purpose="web_scraping_research" />
            <server name="EXA" purpose="enhanced_search_capabilities" />
          </mcp_server_activation>
          
          <parallel_execution max_concurrent="4" />
        </mcp_coordination>
        
        <hook_trigger event="mcp_research_initiated" data="{agent_deployment_status}" />
      </execution>
    </step>

    <step name="documentation_scraping_execution" priority="high">
      <instructions>
        Execute comprehensive documentation scraping following AAI research excellence protocols:
        - Scrape 30-100 pages of official documentation
        - Prioritize official sources over secondary materials
        - Apply source authority weighting
        - Generate structured documentation archive
      </instructions>
      
      <execution>
        <documentation_scraping>
          <source_prioritization>
            <priority_1>official_documentation</priority_1>
            <priority_2>academic_research</priority_2>
            <priority_3>technical_specifications</priority_3>
            <priority_4>community_resources</priority_4>
          </source_prioritization>
          
          <scraping_parameters>
            <page_limit_min>30</page_limit_min>
            <page_limit_max>100</page_limit_max>
            <content_quality_threshold>85</content_quality_threshold>
            <source_authority_weighting>true</source_authority_weighting>
          </scraping_parameters>
          
          <output_structure>
            <directory>Research/{research_topic}/official-documentation/</directory>
            <metadata_tracking>true</metadata_tracking>
            <source_attribution>comprehensive</source_attribution>
          </output_structure>
        </documentation_scraping>
        
        <hook_trigger event="documentation_scraping_completed" data="{pages_analyzed}" />
      </execution>
    </step>

    <step name="epistemological_validation" priority="critical">
      <instructions>
        Apply AAI's epistemological framework for knowledge validation:
        - Evaluate "how we know what we know" for each finding
        - Assess source reliability and authority
        - Generate confidence scores (70-95% range)
        - Document validation rationale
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
          
          <output_generation>
            <directory>Research/{research_topic}/confidence-assessments/</directory>
            <files>
              <file>epistemological-analysis.md</file>
              <file>confidence-scores.json</file>
              <file>validation-rationale.md</file>
            </files>
          </output_generation>
        </epistemological_analysis>
        
        <hook_trigger event="epistemological_validation_completed" data="{confidence_assessment}" />
      </execution>
    </step>

    <step name="bmad_structured_synthesis" priority="high">
      <instructions>
        Generate B-MAD methodology structured research synthesis:
        - Apply B-MAD template framework
        - Create hierarchical analysis structure
        - Include interactive elicitation results
        - Generate actionable recommendations
      </instructions>
      
      <execution>
        <bmad_synthesis>
          <template_application>
            <base_template>market-research-tmpl.yaml</base_template>
            <adaptations>
              <adaptation target="research_objectives">AAI epistemological framework</adaptation>
              <adaptation target="methodology">confidence scoring integration</adaptation>
              <adaptation target="analysis_sections">implementation patterns</adaptation>
            </adaptations>
          </template_application>
          
          <structured_output>
            <sections>
              <section name="executive_summary" priority="high" />
              <section name="research_methodology" priority="medium" />
              <section name="findings_analysis" priority="high" />
              <section name="confidence_assessment" priority="critical" />
              <section name="implementation_recommendations" priority="high" />
              <section name="prp_integration_readiness" priority="medium" />
            </sections>
          </structured_output>
          
          <file_generation>
            <primary_output>Research/{research_topic}/research-plan.md</primary_output>
            <supporting_files>
              <file>Research/{research_topic}/bmad-synthesis.yaml</file>
              <file>Research/{research_topic}/interactive-elicitation-results.md</file>
            </supporting_files>
          </file_generation>
        </bmad_synthesis>
        
        <hook_trigger event="bmad_synthesis_completed" data="{synthesis_results}" />
      </execution>
    </step>

    <step name="implementation_pattern_extraction" priority="medium">
      <instructions>
        Extract implementation patterns and create reusable templates:
        - Identify successful solution patterns
        - Document architectural approaches
        - Create solution templates for future use
        - Update AAI standards documentation
      </instructions>
      
      <execution>
        <pattern_extraction>
          <analysis_focus>
            <focus_area>architectural_patterns</focus_area>
            <focus_area>implementation_strategies</focus_area>
            <focus_area>integration_approaches</focus_area>
            <focus_area>quality_assurance_methods</focus_area>
          </analysis_focus>
          
          <template_generation>
            <target_directory>AI-Intelligence/brain/standards/solution-templates/</target_directory>
            <template_format>structured_markdown</template_format>
            <reusability_score_threshold>75</reusability_score_threshold>
          </template_generation>
          
          <standards_update>
            <update_target>AI-Intelligence/brain/standards/</update_target>
            <documentation_integration>true</documentation_integration>
          </standards_update>
        </pattern_extraction>
        
        <hook_trigger event="implementation_patterns_extracted" data="{pattern_analysis}" />
      </execution>
    </step>

    <step name="prp_integration_preparation" priority="medium">
      <instructions>
        Prepare research results for seamless /generate-prp integration:
        - Generate PRP-ready documentation structure
        - Create implementation roadmap
        - Assess technical feasibility
        - Document integration requirements
      </instructions>
      
      <execution>
        <prp_preparation>
          <integration_assessment>
            <technical_feasibility>{confidence_score}</technical_feasibility>
            <resource_requirements>documented</resource_requirements>
            <implementation_complexity>assessed</implementation_complexity>
            <risk_factors>identified</risk_factors>
          </integration_assessment>
          
          <prp_ready_structure>
            <directory>Research/{research_topic}/prp-integration-ready/</directory>
            <files>
              <file>project-requirements-draft.md</file>
              <file>technical-feasibility-assessment.md</file>
              <file>implementation-roadmap.md</file>
              <file>resource-requirements.md</file>
              <file>risk-assessment.md</file>
            </files>
          </prp_ready_structure>
          
          <integration_metadata>
            <generate_prp_compatibility>true</generate_prp_compatibility>
            <handoff_requirements>documented</handoff_requirements>
          </integration_metadata>
        </prp_preparation>
        
        <hook_trigger event="prp_integration_prepared" data="{prp_readiness_status}" />
      </execution>
    </step>

    <step name="quality_validation_final" priority="critical">
      <instructions>
        Perform final quality validation and success verification:
        - Validate all confidence thresholds met
        - Verify output completeness
        - Check integration requirements
        - Generate success metrics
      </instructions>
      
      <blocking_validation>
        <validate>confidence_threshold_compliance</validate>
        <validate>research_depth_requirement_met</validate>
        <validate>output_structure_completeness</validate>
        <validate>epistemological_framework_adherence</validate>
        <threshold>95</threshold>
      </blocking_validation>
      
      <execution>
        <quality_assessment>
          <metrics_calculation>
            <metric name="research_depth_achieved">{pages_analyzed}</metric>
            <metric name="confidence_score_average">{average_confidence}</metric>
            <metric name="validation_success_rate">{validation_percentage}</metric>
            <metric name="integration_readiness">{prp_compatibility}</metric>
          </metrics_calculation>
          
          <success_criteria_validation>
            <criterion>minimum_research_depth_30_pages</criterion>
            <criterion>confidence_threshold_achievement</criterion>
            <criterion>epistemological_validation_completion</criterion>
            <criterion>bmad_synthesis_generation</criterion>
            <criterion>prp_integration_preparation</criterion>
          </success_criteria_validation>
          
          <final_reporting>
            <success_summary>generated</success_summary>
            <recommendations_list>compiled</recommendations_list>
            <next_steps_documentation>created</next_steps_documentation>
          </final_reporting>
        </quality_assessment>
        
        <hook_trigger event="research_command_completed" data="{final_results}" />
      </execution>
    </step>
  </workflow>

  <error_handling>
    <fallback_strategies>
      <strategy priority="1">reduce_research_scope_gracefully</strategy>
      <strategy priority="2">adjust_confidence_thresholds</strategy>
      <strategy priority="3">partial_completion_with_recommendations</strategy>
    </fallback_strategies>
    
    <error_templates>
      <template source="brain/configs/research-error-templates.md" />
    </error_templates>
    
    <recovery_protocols>
      <protocol name="mcp_server_failure">switch_to_backup_agents</protocol>
      <protocol name="documentation_access_failure">alternative_source_activation</protocol>
      <protocol name="confidence_threshold_failure">epistemological_framework_adjustment</protocol>
    </recovery_protocols>
  </error_handling>

  <integration_hooks>
    <pre_execution>
      <hook name="research_command_validation" />
      <hook name="system_readiness_check" />
    </pre_execution>
    
    <post_execution>
      <hook name="almanac_auto_update" />
      <hook name="dashboard_metrics_update" />
      <hook name="success_pattern_documentation" />
    </post_execution>
    
    <error_hooks>
      <hook name="error_analysis_documentation" />
      <hook name="failure_pattern_learning" />
    </error_hooks>
  </integration_hooks>
</roman_command>
```

## Supporting Configuration References

- **Validation Gates**: `brain/configs/research-validation-gates.md`
- **Error Templates**: `brain/configs/research-error-templates.md`
- **Implementation Pattern**: `brain/standards/solution-templates/research-command-implementation-pattern.md`
- **Research Orchestrator**: `brain/modules/intelligence_layer/research_orchestrator.py`