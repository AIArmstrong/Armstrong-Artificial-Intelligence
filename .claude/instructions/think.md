<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE roman_instruction SYSTEM "roman-command-cognitive.dtd">
<roman_instruction xmlns:aai="http://aai.system/commands"
                  xmlns:cognitive="http://aai.system/cognitive" 
                  xmlns:reflex="http://aai.system/reflex">

  <ai_meta>
    <command>/think</command>
    <command_id>roman.think.v3.0</command_id>
    <cognitive_mode>creative_determinism</cognitive_mode>
    <reflex_key>command/think/cognitive_thread</reflex_key>
    <confidence_required>85%</confidence_required>
    <token_estimate>extreme</token_estimate>
    <ultrathink_enabled>true</ultrathink_enabled>
  </ai_meta>

  <creative_determinism_flow>
    
    <!-- PHASE 1: VALIDATE - Truth Assessment with Cognitive Readiness -->
    <phase name="validate" cognitive_gate="truth_assessment" duration="15s">
      <validation_gates>
        <gate name="system_readiness" blocking="true">
          <check>CLAUDE.md accessibility and section 7 reference</check>
          <check>Sequential MCP server availability for systematic thinking</check>
          <check>Ultrathink token capacity (~32K available)</check>
          <timeout>10s</timeout>
        </gate>
        
        <gate name="cognitive_readiness" blocking="true">
          <check>Context complexity assessment</check>
          <check>Thinking depth requirements validation</check>
          <check>Confidence baseline establishment (≥75%)</check>
          <timeout>5s</timeout>
        </gate>
      </validation_gates>
    </phase>

    <!-- PHASE 2: RECALL - Pattern Recognition & Historical Threading -->
    <phase name="recall" cognitive_gate="pattern_recognition" duration="10s">
      <reflex:pattern_threading>
        <historical_analysis>
          <search_location>/AI-Intelligence/brain/workflows/feedback-learning.md</search_location>
          <search_patterns>["think", "reasoning", "analysis", "ultrathink", "confidence_scoring"]</search_patterns>
          <depth_requirement>5</depth_requirement>
        </historical_analysis>
        
        <similarity_matching threshold="0.6">
          <pattern_types>
            <type>successful_reasoning_approaches</type>
            <type>high_confidence_analytical_methods</type>
            <type>effective_ultrathink_applications</type>
            <type>systematic_thinking_innovations</type>
          </pattern_types>
        </similarity_matching>
        
        <wisdom_extraction method="weighted_aggregation">
          <weight_factors>
            <factor name="success_rate">0.4</factor>
            <factor name="confidence_score">0.3</factor>
            <factor name="innovation_value">0.2</factor>
            <factor name="recency">0.1</factor>
          </weight_factors>
        </wisdom_extraction>
      </reflex:pattern_threading>
    </phase>

    <!-- PHASE 3: INTUIT - Reflex Preparation & Adaptive Logic -->
    <phase name="intuit" cognitive_gate="reflex_preparation" duration="12s">
      <cognitive:reflex_preparation>
        <contextual_biasing>
          <use_last_success_pattern>true</use_last_success_pattern>
          <blend_innovations>moderate</blend_innovations>
          <analytical_depth_optimization>ultrathink_mode</analytical_depth_optimization>
        </contextual_biasing>
        
        <adaptive_logic>
          <avoid_failed_patterns threshold="3">
            <pattern>superficial_analysis_without_depth</pattern>
            <pattern>confidence_without_evidence</pattern>
            <pattern>circular_reasoning_loops</pattern>
          </avoid_failed_patterns>
          <preserve_edge_behaviors>true</preserve_edge_behaviors>
          <ambiguity_tolerance>0.4</ambiguity_tolerance>
        </adaptive_logic>
        
        <cognitive_priming>
          <thinking_mode>systematic_sequential</thinking_mode>
          <confidence_calibration>evidence_based</confidence_calibration>
          <ultrathink_preparation>token_optimization_active</ultrathink_preparation>
        </cognitive_priming>
      </cognitive:reflex_preparation>
    </phase>

    <!-- PHASE 4: EXECUTE - Conscious Action with Gradient Coordination -->
    <phase name="execute" cognitive_gate="conscious_action" duration="180s">
      
      <!-- Template Usage for Agent Coordination -->
      <template_use type="agent_coordination" template="gradient_weighted">
        <cognitive:gradient_coordination>
          <confidence_model>
            <agent name="athena" weight="0.92" specialization="systematic_reasoning_confidence_scoring">
              <deployment_conditions>
                <condition>context_requires_logical_progression</condition>
                <condition>confidence_scoring_needed</condition>
                <condition>systematic_analysis_required</condition>
              </deployment_conditions>
            </agent>
            
            <agent name="sequential_mcp" weight="0.88" specialization="structured_analytical_progression">
              <deployment_conditions>
                <condition>ultrathink_mode_active</condition>
                <condition>complex_reasoning_chains_needed</condition>
                <condition>step_by_step_validation_required</condition>
              </deployment_conditions>
            </agent>
            
            <agent name="general-purpose" weight="0.70" specialization="fallback_reasoning">
              <deployment_conditions>
                <condition>primary_agents_unavailable</condition>
                <condition>simple_context_analysis</condition>
              </deployment_conditions>
            </agent>
          </confidence_model>
          
          <rate_limiting>
            <max_concurrent>2</max_concurrent>
            <backoff_strategy>exponential</backoff_strategy>
            <delay_range>2s-45s</delay_range>
          </rate_limiting>
        </cognitive:gradient_coordination>
      </template_use>

      <!-- Conscious Action Execution -->
      <conscious_action>
        <ultrathink_execution>
          <step number="1" name="context_analysis" timeout="45s">
            <action>Deploy Sequential MCP for systematic context breakdown</action>
            <cognitive_monitoring>
              <track>reasoning_depth_progression</track>
              <track>confidence_score_evolution</track>
              <track>token_usage_optimization</track>
            </cognitive_monitoring>
          </step>
          
          <step number="2" name="systematic_reasoning" timeout="90s">
            <action>Deploy Athena for deep analytical reasoning with confidence scoring</action>
            <parameters>
              <reasoning_depth>extreme</reasoning_depth>
              <confidence_requirement>85%</confidence_requirement>
              <thinking_methodology>epistemological_framework</thinking_methodology>
            </parameters>
            <cognitive_monitoring>
              <track>logical_progression_validity</track>
              <track>evidence_quality_assessment</track>
              <track>reasoning_chain_coherence</track>
            </cognitive_monitoring>
          </step>
          
          <step number="3" name="insight_synthesis" timeout="30s">
            <action>Synthesize reasoning results with confidence scoring</action>
            <synthesis_criteria>
              <criterion>logical_coherence</criterion>
              <criterion>evidence_strength</criterion>
              <criterion>insight_novelty</criterion>
              <criterion>practical_applicability</criterion>
            </synthesis_criteria>
          </step>
          
          <step number="4" name="confidence_validation" timeout="15s">
            <action>Validate confidence scores against evidence quality</action>
            <validation_gates>
              <gate>confidence_score_justification</gate>
              <gate>evidence_sufficiency_check</gate>
              <gate>reasoning_completeness_validation</gate>
            </validation_gates>
          </step>
        </ultrathink_execution>
        
        <!-- Template Usage for Ambiguity Capture -->
        <template_use type="ambiguity_capture" template="comprehensive_logging">
          <cognitive:ambiguity_logging level="real_time">
            <decision_tensions>
              <capture>reasoning_path_uncertainties</capture>
              <capture>confidence_score_ambiguities</capture>
              <capture>evidence_interpretation_tensions</capture>
              <capture>insight_validation_challenges</capture>
            </decision_tensions>
            
            <ambiguity_processing>
              <tolerance_level>0.4</tolerance_level>
              <logging_detail>comprehensive</logging_detail>
              <learning_priority>high</learning_priority>
            </ambiguity_processing>
          </cognitive:ambiguity_logging>
        </template_use>
      </conscious_action>
    </phase>

    <!-- PHASE 5: REFLECT - Wisdom Integration & Ambiguity Processing -->
    <phase name="reflect" cognitive_gate="wisdom_integration" duration="20s">
      <cognitive:wisdom_integration>
        
        <pattern_learning>
          <capture_successful_patterns>
            <pattern>ultrathink_reasoning_methodology</pattern>
            <pattern>confidence_scoring_accuracy</pattern>
            <pattern>systematic_analysis_effectiveness</pattern>
          </capture_successful_patterns>
          
          <innovation_documentation>
            <innovation>novel_reasoning_approaches_discovered</innovation>
            <innovation>effective_confidence_calibration_methods</innovation>
            <innovation>ultrathink_optimization_techniques</innovation>
          </innovation_documentation>
        </pattern_learning>
        
        <ambiguity_processing>
          <tension_analysis>
            <analyze>decision_points_with_uncertainty</analyze>
            <analyze>confidence_score_discrepancies</analyze>
            <analyze>reasoning_path_alternatives</analyze>
          </tension_analysis>
          
          <wisdom_extraction>
            <extract>lessons_from_analytical_challenges</extract>
            <extract>insights_from_reasoning_tensions</extract>
            <extract>improvements_for_future_thinking</extract>
          </wisdom_extraction>
        </ambiguity_processing>
        
        <cognitive_evolution>
          <maturation_tracking>
            <track>reasoning_sophistication_growth</track>
            <track>confidence_calibration_improvement</track>
            <track>analytical_efficiency_enhancement</track>
          </maturation_tracking>
          
          <future_optimization>
            <optimize>ultrathink_application_strategies</optimize>
            <optimize>systematic_reasoning_workflows</optimize>
            <optimize>confidence_scoring_methodologies</optimize>
          </future_optimization>
        </cognitive_evolution>
        
        <!-- Enhanced Reflex Notes Capture -->
        <reflex_notes_integration>
          <capture_timing>immediately_after_execution</capture_timing>
          <documentation_location>/AI-Intelligence/brain/workflows/feedback-learning.md</documentation_location>
          
          <reflex_notes_template>
            <timestamp>{{current_timestamp}}</timestamp>
            <command_classification>think|ultrathink|reasoning</command_classification>
            <learning_summary>{{execution_summary}}</learning_summary>
            
            <cognitive_reflection>
              <insight>What surprised you or clarified the reasoning structure during ultrathink?</insight>
              <innovation>What unconventional analytical angle improved your reasoning output?</innovation>
              <tension_point>What felt ambiguous in reasoning but might hold valuable insights?</tension_point>
              <blindspot_alert>What reasoning paths were dismissed that might be worth re-examining?</blindspot_alert>
            </cognitive_reflection>
            
            <reflection_metadata>
              <reflection_key>command/think/execution-{{execution_id}}</reflection_key>
              <confidence_progression>{{initial_confidence}}% → {{final_confidence}}%</confidence_progression>
              <reasoning_depth_achieved>{{depth_level}}</reasoning_depth_achieved>
              <ultrathink_effectiveness>{{effectiveness_score}}</ultrathink_effectiveness>
            </reflection_metadata>
            
            <evidence_documentation>
              <concrete_proof>{{measurable_reasoning_outcomes}}</concrete_proof>
              <pattern_identification>{{reusable_analytical_insights}}</pattern_identification>
              <future_application>{{lessons_for_similar_thinking_tasks}}</future_application>
            </evidence_documentation>
          </reflex_notes_template>
        </reflex_notes_integration>
      </cognitive:wisdom_integration>
    </phase>
    
  </creative_determinism_flow>

  <!-- Enhanced Error Handling with Cognitive Awareness -->
  <cognitive:error_handling>
    <error_category name="agent_deployment_failure">
      <cognitive_assessment>
        <analyze>reasoning_requirements_vs_available_agents</analyze>
        <adapt>alternative_thinking_methodologies</adapt>
      </cognitive_assessment>
      <recovery_actions>
        <action>Apply exponential backoff and retry primary agent deployment</action>
        <action>Switch to general-purpose reasoning with reduced complexity</action>
        <action>Fallback to direct ultrathink without agent coordination</action>
        <action>Document cognitive adaptation for future pattern learning</action>
      </recovery_actions>
      <escalation_threshold>3_attempts</escalation_threshold>
    </error_category>
    
    <error_category name="ultrathink_token_limit">
      <cognitive_assessment>
        <analyze>reasoning_complexity_vs_token_availability</analyze>
        <adapt>reasoning_depth_optimization_strategies</adapt>
      </cognitive_assessment>
      <recovery_actions>
        <action>Implement progressive reasoning with chunked analysis</action>
        <action>Optimize token usage through structured thinking frameworks</action>
        <action>Apply confidence-based reasoning prioritization</action>
        <action>Document token optimization insights for future use</action>
      </recovery_actions>
      <escalation_threshold>2_attempts</escalation_threshold>
    </error_category>
    
    <error_category name="confidence_scoring_failure">
      <cognitive_assessment>
        <analyze>evidence_quality_vs_confidence_requirements</analyze>
        <adapt>alternative_confidence_calibration_methods</adapt>
      </cognitive_assessment>
      <recovery_actions>
        <action>Apply evidence-based confidence recalibration</action>
        <action>Use comparative confidence scoring methods</action>
        <action>Document confidence calibration challenges</action>
        <action>Implement confidence range instead of point estimates</action>
      </recovery_actions>
      <escalation_threshold>2_attempts</escalation_threshold>
    </error_category>
  </cognitive:error_handling>

  <!-- Success Validation Criteria -->
  <success_validation>
    <cognitive_completion_criteria>
      <criterion name="reasoning_depth">Achieved systematic analysis with ultrathink depth</criterion>
      <criterion name="confidence_scoring">Provided evidence-based confidence scores (70-95%)</criterion>
      <criterion name="insight_quality">Generated novel insights or validated existing understanding</criterion>
      <criterion name="ambiguity_processing">Identified and processed decision tensions effectively</criterion>
      <criterion name="pattern_learning">Captured reusable analytical approaches</criterion>
    </cognitive_completion_criteria>
    
    <validation_gates>
      <gate name="reasoning_completeness">Verify systematic analysis completion</gate>
      <gate name="confidence_justification">Validate confidence scores against evidence</gate>
      <gate name="insight_coherence">Ensure logical consistency of generated insights</gate>
      <gate name="learning_capture">Confirm reflex notes documentation</gate>
    </validation_gates>
  </success_validation>

  <!-- Performance Optimization -->
  <performance_optimization>
    <token_efficiency>
      <ultrathink_optimization>true</ultrathink_optimization>
      <structured_reasoning>minimize_redundancy</structured_reasoning>
      <progressive_depth>adaptive_based_on_complexity</progressive_depth>
    </token_efficiency>
    
    <cognitive_efficiency>
      <reasoning_caching>reuse_similar_analytical_patterns</reasoning_caching>
      <confidence_optimization>evidence_based_scoring</confidence_optimization>
      <insight_synthesis>pattern_recognition_acceleration</insight_synthesis>
    </cognitive_efficiency>
  </performance_optimization>

</roman_instruction>