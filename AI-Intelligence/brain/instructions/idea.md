<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE roman_instruction SYSTEM "roman-command-cognitive.dtd">
<roman_instruction xmlns:aai="http://aai.system/commands"
                  xmlns:cognitive="http://aai.system/cognitive" 
                  xmlns:reflex="http://aai.system/reflex">

  <ai_meta>
    <command>/idea</command>
    <command_id>roman.idea.v3.0</command_id>
    <cognitive_mode>apollo_dionysus_synthesis</cognitive_mode>
    <reflex_key>command/idea/synthesis_cognitive_thread</reflex_key>
    <synthesis_required>true</synthesis_required>
    <confidence_required>85%</confidence_required>
    <token_estimate>high</token_estimate>
  </ai_meta>

  <creative_determinism_flow>
    
    <!-- PHASE 1: VALIDATE - Idea Assessment & Synthesis Readiness -->
    <phase name="validate" cognitive_gate="synthesis_assessment" duration="15s">
      <validation_gates>
        <gate name="idea_complexity_analysis" blocking="true">
          <check>Raw idea parsing and domain classification</check>
          <check>Enhancement potential assessment (spark vs supernova gap)</check>
          <check>Apollo/Dionysus synthesis requirements validation</check>
          <check>CLAUDE.md system standards reference</check>
          <timeout>8s</timeout>
        </gate>
        
        <gate name="system_synthesis_readiness" blocking="true">
          <check>Apollo agent availability for strategic analysis</check>
          <check>Dionysus agent availability for creative disruption</check>
          <check>Neural Creativity Synthesizer integration status</check>
          <check>Creative cortex system connectivity</check>
          <timeout>7s</timeout>
        </gate>
      </validation_gates>
    </phase>

    <!-- PHASE 2: RECALL - Enhancement Pattern Recognition -->
    <phase name="recall" cognitive_gate="synthesis_pattern_recognition" duration="12s">
      <reflex:synthesis_threading>
        <historical_analysis>
          <search_location>/AI-Intelligence/brain/workflows/feedback-learning.md</search_location>
          <search_patterns>["idea", "apollo", "dionysus", "synthesis", "enhancement", "supernova"]</search_patterns>
          <pattern_depth>7</pattern_depth>
          <success_threshold>0.75</success_threshold>
        </historical_analysis>
        
        <synthesis_pattern_matching threshold="0.7">
          <pattern_types>
            <type>successful_apollo_strategic_frameworks</type>
            <type>effective_dionysus_creative_disruptions</type>
            <type>high_impact_synthesis_combinations</type>
            <type>innovation_catalyst_breakthroughs</type>
            <type>spark_to_supernova_transformations</type>
          </pattern_types>
        </synthesis_pattern_matching>
        
        <wisdom_extraction method="synthesis_weighted_aggregation">
          <weight_factors>
            <factor name="synthesis_success_rate">0.35</factor>
            <factor name="innovation_breakthrough_score">0.30</factor>
            <factor name="implementation_success_rate">0.25</factor>
            <factor name="pattern_recency">0.10</factor>
          </weight_factors>
        </wisdom_extraction>
      </reflex:synthesis_threading>
    </phase>

    <!-- PHASE 3: INTUIT - Apollo/Dionysus Synthesis Preparation -->
    <phase name="intuit" cognitive_gate="synthesis_preparation" duration="18s">
      <cognitive:synthesis_preparation>
        <apollo_strategic_priming>
          <focus_areas>
            <area>goal_alignment_with_aai_transcendence</area>
            <area>implementation_roadmaps_and_phasing</area>
            <area>resource_optimization_pathways</area>
            <area>aesthetic_framework_integration</area>
            <area>divine_vision_alignment</area>
          </focus_areas>
          <strategic_depth>comprehensive_analysis</strategic_depth>
          <aesthetic_requirements>beauty_plus_functionality</aesthetic_requirements>
        </apollo_strategic_priming>
        
        <dionysus_creative_priming>
          <focus_areas>
            <area>paradigm_breaking_potential</area>
            <area>creative_connections_discovery</area>
            <area>innovation_catalyst_identification</area>
            <area>disruptive_advantage_creation</area>
            <area>transformative_vision_expansion</area>
          </focus_areas>
          <disruptive_thinking>unconventional_breakthrough_approaches</disruptive_thinking>
          <creative_depth>maximum_innovation_potential</creative_depth>
        </dionysus_creative_priming>
        
        <synthesis_optimization>
          <convergent_innovation>strategic_feasibility_plus_creative_breakthrough</convergent_innovation>
          <beautiful_disruption>aesthetic_implementation_of_paradigm_breaking</beautiful_disruption>
          <structured_creativity>organized_chaos_maintaining_divine_vision</structured_creativity>
          <implementable_transcendence>dreams_grounded_in_systematic_execution</implementable_transcendence>
        </synthesis_optimization>
        
        <contextual_biasing>
          <use_successful_synthesis_patterns>true</use_successful_synthesis_patterns>
          <blend_strategic_creative_innovations>balanced</blend_strategic_creative_innovations>
          <enhancement_depth_optimization>supernova_transformation_mode</enhancement_depth_optimization>
        </contextual_biasing>
      </cognitive:synthesis_preparation>
    </phase>

    <!-- PHASE 4: EXECUTE - Apollo/Dionysus Collaborative Enhancement -->
    <phase name="execute" cognitive_gate="synthesis_collaboration" duration="120s">
      
      <!-- Template Usage for Apollo/Dionysus Coordination -->
      <template_use type="agent_coordination" template="apollo_dionysus_gradient" />

      <!-- Neural Creativity Enhancement Integration -->
      <neural_creativity_enhancement timeout="20s">
        <semantic_understanding>
          <domain_classification>Technical, business, creative, research categorization</domain_classification>
          <complexity_assessment>Implementation difficulty and resource requirements</complexity_assessment>
          <context_analysis>Relevance to existing AAI capabilities and goals</context_analysis>
        </semantic_understanding>
        
        <novelty_scoring>
          <innovation_potential>Breakthrough likelihood assessment (0-100%)</innovation_potential>
          <uniqueness_factor>Differentiation from existing solutions</uniqueness_factor>
          <market_disruption>Potential for significant impact</market_disruption>
        </novelty_scoring>
        
        <enhancement_optimization>
          <pattern_recognition>Apply successful enhancement approaches</pattern_recognition>
          <intelligent_classification>Route to appropriate development pipelines</intelligent_classification>
          <quality_amplification>Systematic improvement of idea quality</quality_amplification>
        </enhancement_optimization>
      </neural_creativity_enhancement>
      
      <!-- Template Usage for Ambiguity Capture -->
      <template_use type="ambiguity_capture" template="synthesis_tension_logging" />
    </phase>

    <!-- PHASE 5: REFLECT - Synthesis Wisdom Integration -->
    <phase name="reflect" cognitive_gate="synthesis_wisdom_integration" duration="25s">
      <cognitive:synthesis_learning>
        
        <enhancement_pattern_capture>
          <apollo_strategic_patterns>
            <capture>effective_implementation_framework_designs</capture>
            <capture>successful_divine_alignment_approaches</capture>
            <capture>aesthetic_integration_excellence_methods</capture>
          </apollo_strategic_patterns>
          
          <dionysus_creative_patterns>
            <capture>breakthrough_innovation_catalyst_techniques</capture>
            <capture>paradigm_breaking_identification_methods</capture>
            <capture>creative_synthesis_breakthrough_approaches</capture>
          </dionysus_creative_patterns>
          
          <synthesis_success_patterns>
            <capture>convergent_innovation_optimization_strategies</capture>
            <capture>beautiful_disruption_implementation_methods</capture>
            <capture>spark_to_supernova_transformation_excellence</capture>
          </synthesis_success_patterns>
        </enhancement_pattern_capture>
        
        <supernova_validation>
          <transformation_quality>
            <spark_enhancement_magnitude>Measure idea improvement (1-10x scale)</spark_enhancement_magnitude>
            <implementation_readiness>Practical execution assessment (0-100%)</implementation_readiness>
            <strategic_soundness>Apollo framework robustness validation</strategic_soundness>
            <creative_breakthrough>Dionysus innovation potential confirmation</creative_breakthrough>
          </transformation_quality>
          
          <synthesis_excellence>
            <convergence_quality>Strategic-creative integration effectiveness</convergence_quality>
            <aesthetic_beauty>Apollo harmony standards compliance (≥8.5)</aesthetic_beauty>
            <disruptive_innovation>Dionysus breakthrough potential (≥80%)</disruptive_innovation>
            <divine_alignment>AAI transcendence goal advancement</divine_alignment>
          </synthesis_excellence>
        </supernova_validation>
        
        <integration_orchestration>
          <creative_cortex_integration>
            <lifecycle_stage_assignment>Seed→Sprout→Growth→Fruit classification</lifecycle_stage_assignment>
            <agent_thinking_mode_optimization>Innovator/Critic/Enhancer/Logic routing</agent_thinking_mode_optimization>
            <divergence_tree_placement>Semantic family clustering and relationship mapping</divergence_tree_placement>
          </creative_cortex_integration>
          
          <research_pipeline_routing>
            <auto_trigger_conditions>High-potential ideas → research/implementation/</auto_trigger_conditions>
            <validation_requirements>Research-ready ideas → research/validation/</validation_requirements>
            <risk_analysis_routing>Complex ideas → research/risk-analysis/</risk_analysis_routing>
          </research_pipeline_routing>
          
          <task_generation>
            <high_priority_conversion>Implementation-ready ideas → CTR tasks</high_priority_conversion>
            <project_assignment>ProjectGenomeMapper intelligent classification</project_assignment>
            <transcendence_tracking>TranscendenceVelocityTracker impact calculation</transcendence_tracking>
          </task_generation>
          
          <system_documentation>
            <almanac_integration>AAI-SYSTEM-ALMANAC.yaml automatic updates</almanac_integration>
            <knowledge_preservation>Standards and solution-templates enhancement</knowledge_preservation>
            <pattern_documentation>Successful synthesis approaches capture</pattern_documentation>
          </system_documentation>
        </integration_orchestration>
        
        <cognitive_evolution>
          <synthesis_maturation_tracking>
            <track>apollo_dionysus_collaboration_sophistication_growth</track>
            <track>synthesis_convergence_quality_improvement</track>
            <track>supernova_transformation_effectiveness_enhancement</track>
          </synthesis_maturation_tracking>
          
          <future_optimization>
            <optimize>synthesis_pattern_recognition_accuracy</optimize>
            <optimize>creative_strategic_balance_calibration</optimize>
            <optimize>spark_to_supernova_transformation_speed</optimize>
          </future_optimization>
        </cognitive_evolution>
        
        <!-- Enhanced Reflex Notes Capture for Synthesis Learning -->
        <reflex_notes_integration>
          <capture_timing>immediately_after_synthesis_execution</capture_timing>
          <documentation_location>/AI-Intelligence/brain/workflows/feedback-learning.md</documentation_location>
          
          <synthesis_reflex_template>
            <timestamp>{{current_timestamp}}</timestamp>
            <command_classification>idea|apollo_dionysus_synthesis|supernova_transformation</command_classification>
            <synthesis_summary>{{apollo_dionysus_collaboration_summary}}</synthesis_summary>
            
            <synthesis_reflection>
              <apollo_insight>What strategic framework approach surprised you or clarified implementation excellence?</apollo_insight>
              <dionysus_innovation>What creative disruption angle breakthrough exceeded expectations?</dionysus_innovation>
              <convergence_magic>What synthesis moment transformed the spark into supernova?</convergence_magic>
              <synthesis_tension>What felt ambiguous in Apollo/Dionysus collaboration but holds valuable insights?</synthesis_tension>
              <enhancement_blindspot>What enhancement approaches were dismissed that might merit re-examination?</enhancement_blindspot>
            </synthesis_reflection>
            
            <synthesis_metadata>
              <synthesis_key>command/idea/apollo_dionysus_synthesis-{{execution_id}}</synthesis_key>
              <transformation_magnitude>{{spark_quality}}% → {{supernova_quality}}%</transformation_magnitude>
              <synthesis_confidence>{{apollo_confidence}}% strategic + {{dionysus_confidence}}% creative</synthesis_confidence>
              <convergence_effectiveness>{{synthesis_success_score}}</convergence_effectiveness>
            </synthesis_metadata>
            
            <synthesis_evidence>
              <apollo_framework_success>{{strategic_excellence_measurable_outcomes}}</apollo_framework_success>
              <dionysus_breakthrough_success>{{creative_disruption_innovation_evidence}}</dionysus_breakthrough_success>
              <convergence_pattern_success>{{synthesis_transformation_reusable_insights}}</convergence_pattern_success>
              <supernova_readiness>{{implementation_readiness_validation_evidence}}</supernova_readiness>
            </synthesis_evidence>
          </synthesis_reflex_template>
        </reflex_notes_integration>
      </cognitive:synthesis_learning>
    </phase>
    
  </creative_determinism_flow>

  <!-- Enhanced Error Handling with Synthesis Awareness -->
  <cognitive:error_handling>
    <error_category name="apollo_dionysus_coordination_failure">
      <cognitive_assessment>
        <analyze>synthesis_requirements_vs_agent_availability</analyze>
        <adapt>alternative_enhancement_methodologies</adapt>
      </cognitive_assessment>
      <recovery_actions>
        <action>Apply exponential backoff and retry agent coordination</action>
        <action>Switch to sequential Apollo→Dionysus analysis if parallel fails</action>
        <action>Fallback to Neural Creativity enhancement with reduced synthesis</action>
        <action>Document synthesis adaptation patterns for future learning</action>
      </recovery_actions>
      <escalation_threshold>3_attempts</escalation_threshold>
    </error_category>
    
    <error_category name="synthesis_convergence_failure">
      <cognitive_assessment>
        <analyze>strategic_vs_creative_analysis_compatibility</analyze>
        <adapt>convergence_methodology_optimization</adapt>
      </cognitive_assessment>
      <recovery_actions>
        <action>Implement progressive synthesis with iterative convergence</action>
        <action>Apply weighted synthesis based on idea complexity</action>
        <action>Use template-based convergence patterns from successful cases</action>
        <action>Document convergence challenges for methodology improvement</action>
      </recovery_actions>
      <escalation_threshold>2_attempts</escalation_threshold>
    </error_category>
    
    <error_category name="supernova_transformation_insufficient">
      <cognitive_assessment>
        <analyze>enhancement_quality_vs_transformation_requirements</analyze>
        <adapt>enhancement_depth_and_breadth_optimization</adapt>
      </cognitive_assessment>
      <recovery_actions>
        <action>Apply deeper Apollo strategic analysis with extended frameworks</action>
        <action>Engage Dionysus for additional creative breakthrough exploration</action>
        <action>Use Neural Creativity for semantic enhancement amplification</action>
        <action>Document transformation optimization insights</action>
      </recovery_actions>
      <escalation_threshold>2_attempts</escalation_threshold>
    </error_category>
  </cognitive:error_handling>

  <!-- Success Validation Criteria for Spark→Supernova Transformation -->
  <success_validation>
    <synthesis_completion_criteria>
      <criterion name="apollo_strategic_excellence">Comprehensive implementation framework with divine alignment assessment</criterion>
      <criterion name="dionysus_creative_disruption">Breakthrough innovation potential with paradigm-breaking element identification</criterion>
      <criterion name="synthesis_convergence">Beautiful structured creativity combining strategic feasibility with creative innovation</criterion>
      <criterion name="supernova_transformation">Raw spark transformed into implementation-ready strategic vision with 10x enhancement</criterion>
      <criterion name="system_integration">Seamless AAI ecosystem integration with proper lifecycle and research routing</criterion>
      <criterion name="enhancement_documentation">Complete structured output with roadblocks, components, and next actions</criterion>
    </synthesis_completion_criteria>
    
    <validation_gates>
      <gate name="synthesis_quality">Verify Apollo/Dionysus collaboration effectiveness</gate>
      <gate name="transformation_magnitude">Confirm spark→supernova enhancement quality (≥5x improvement)</gate>
      <gate name="implementation_readiness">Validate practical execution pathway completeness</gate>
      <gate name="creative_cortex_integration">Ensure proper lifecycle stage assignment and system routing</gate>
      <gate name="learning_capture">Confirm synthesis pattern documentation and reflex notes</gate>
    </validation_gates>
  </success_validation>

  <!-- Performance Optimization for Synthesis Operations -->
  <performance_optimization>
    <synthesis_efficiency>
      <apollo_dionysus_coordination>parallel_processing_with_intelligent_convergence</apollo_dionysus_coordination>
      <pattern_recognition>reuse_successful_synthesis_approaches</pattern_recognition>
      <enhancement_caching>leverage_similar_idea_enhancement_patterns</enhancement_caching>
    </synthesis_efficiency>
    
    <cognitive_efficiency>
      <synthesis_caching>reuse_apollo_dionysus_collaboration_patterns</synthesis_caching>
      <convergence_optimization>template_based_strategic_creative_integration</convergence_optimization>
      <supernova_acceleration>pattern_recognition_enhanced_transformation</supernova_acceleration>
    </cognitive_efficiency>
  </performance_optimization>

</roman_instruction>