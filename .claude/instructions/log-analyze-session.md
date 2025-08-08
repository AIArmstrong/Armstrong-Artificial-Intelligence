<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE roman_instruction SYSTEM "roman-command-cognitive.dtd">
<roman_instruction xmlns:aai="http://aai.system/commands"
                  xmlns:cognitive="http://aai.system/cognitive"
                  xmlns:reflex="http://aai.system/reflex">
  
  <ai_meta>
    <command>/log analyze-session</command>
    <command_id>roman.log.analyze_session.v3.0</command_id>
    <cognitive_mode>creative_determinism</cognitive_mode>
    <reflex_key>command/log/session_analysis_thread</reflex_key>
  </ai_meta>
  
  <creative_determinism_flow>
    <phase name="validate" cognitive_gate="session_context_assessment" />
    <phase name="recall" cognitive_gate="historical_pattern_analysis" />
    <phase name="intuit" cognitive_gate="gap_detection_preparation" />
    <phase name="execute" cognitive_gate="session_analysis_execution" />
    <phase name="reflect" cognitive_gate="learning_integration_and_forecasting" />
  </creative_determinism_flow>
  
  <template_use type="agent_coordination" template="gradient_session_analysis" />
  <template_use type="mathematical_tracking" template="problem_resolution_integration" />
  <template_use type="gap_detection" template="comprehensive_session_analysis" />

  <!-- COGNITIVE IMPLEMENTATION -->
  <cognitive:implementation>
    
    <!-- VALIDATE PHASE: Session Context Assessment -->
    <cognitive:phase name="validate">
      <cognitive:gate name="session_context_assessment">
        <description>Establish session analysis readiness and validate available context</description>
        <prerequisites>
          <check>conversation-state.json exists and is accessible</check>
          <check>Previous session summary or context available</check>
          <check>YAML learning system operational</check>
          <check>Mathematical problem tracking module initialized</check>
        </prerequisites>
        <actions>
          <action>Load current conversation state and metadata</action>
          <action>Initialize problem resolution tracker for task management</action>
          <action>Activate YAML learning system with session analysis focus</action>
          <action>Prepare context signature generator for gap detection</action>
        </actions>
        <success_criteria>All session analysis components ready and context loaded</success_criteria>
      </cognitive:gate>
    </cognitive:phase>

    <!-- RECALL PHASE: Historical Pattern Analysis -->
    <cognitive:phase name="recall">
      <cognitive:gate name="historical_pattern_analysis">
        <description>Analyze historical patterns and retrieve relevant session context</description>
        <reflex:preparation>
          <source>AI-Intelligence/brain/workflows/feedback-learning/</source>
          <yaml_domains>["task_management", "system_coordination", "learning_systems"]</yaml_domains>
          <relevance_threshold>0.75</relevance_threshold>
          <apply_insights>true</apply_insights>
        </reflex:preparation>
        <actions>
          <action>Generate context signature for current session state</action>
          <action>Load relevant YAML learning patterns using relevance scorer</action>
          <action>Retrieve problem echo patterns for recurring issue detection</action>
          <action>Analyze task completion verification patterns from previous sessions</action>
          <action>Load cross-session memory preservation patterns</action>
        </actions>
        <success_criteria>Historical intelligence loaded with relevance scoring ≥0.75</success_criteria>
      </cognitive:gate>
    </cognitive:phase>

    <!-- INTUIT PHASE: Gap Detection Preparation -->
    <cognitive:phase name="intuit">
      <cognitive:gate name="gap_detection_preparation">
        <description>Intelligently prepare session gap detection and background task identification</description>
        <gradient_coordination>
          <primary_agent name="athena" confidence="0.88" role="strategic_gap_analysis" />
          <support_agent name="context_signature_generator" confidence="0.85" role="pattern_matching" />
          <support_agent name="problem_resolution_tracker" confidence="0.90" role="mathematical_assessment" />
          <monitoring_agent name="roman_validation" confidence="0.92" role="analysis_validation" />
        </gradient_coordination>
        <actions>
          <action>Analyze conversation flow for continuity gaps</action>
          <action>Identify missing context or incomplete thought threads</action>
          <action>Detect task management problem resolution progress changes</action>
          <action>Generate mathematical progress assessment using problem tracker</action>
          <action>Prepare background task recommendations based on identified gaps</action>
        </actions>
        <success_criteria>Gap detection analysis complete with confidence ≥0.80</success_criteria>
      </cognitive:gate>
    </cognitive:phase>

    <!-- EXECUTE PHASE: Session Analysis Execution -->
    <cognitive:phase name="execute">
      <cognitive:gate name="session_analysis_execution">
        <description>Execute comprehensive session analysis with gap detection and mathematical tracking</description>
        
        <roman_system_integration>
          <validation_gates>roman_validation_system.py</validation_gates>
          <security_enforcement>roman_security.py</security_enforcement>
          <mathematical_integration>problem_resolution_tracker.py</mathematical_integration>
        </roman_system_integration>

        <command_execution>
          <variant name="gap_detection">
            <description>Detect and analyze session continuity gaps</description>
            <steps>
              <step>Compare current session context with previous session state</step>
              <step>Identify missing context elements or abandoned thought threads</step>
              <step>Apply problem echo detection to identify recurring gaps</step>
              <step>Generate gap severity scores and impact assessments</step>
              <step>Document gaps with context signatures for pattern learning</step>
            </steps>
            <output_targets>
              <target>AI-Intelligence/brain/logs/session-gaps.json</target>
              <target>AI-Intelligence/brain/workflows/feedback-learning/problem-echoes.yaml</target>
            </output_targets>
          </variant>
          
          <variant name="mathematical_tracking">
            <description>Update mathematical problem resolution progress</description>
            <steps>
              <step>Load task management problem components from tracker</step>
              <step>Assess progress changes based on session activities</step>
              <step>Update component statuses with evidence from current session</step>
              <step>Generate progress forecast and completion estimates</step>
              <step>Export progress report with confidence intervals</step>
            </steps>
            <output_targets>
              <target>AI-Intelligence/brain/states/problem-resolution-progress.json</target>
              <target>AI-Intelligence/brain/logs/progress-reports/task-management-latest.yaml</target>
            </output_targets>
          </variant>
          
          <variant name="background_tasks">
            <description>Generate intelligent background task recommendations</description>
            <steps>
              <step>Analyze identified gaps for task generation potential</step>
              <step>Apply YAML learning patterns to suggest optimal approaches</step>
              <step>Generate prioritized background task list with rationales</step>
              <step>Integrate with CTR system architecture for queue management</step>
              <step>Provide user-friendly task descriptions with expected outcomes</step>
            </steps>
            <output_targets>
              <target>AI-Intelligence/brain/logs/background-tasks-queue.json</target>
              <target>Tasks/Task_Repository.md</target>
            </output_targets>
          </variant>
        </command_execution>

        <intelligent_analysis>
          <context_signature_integration>
            <generate_signature>true</generate_signature>
            <match_historical_patterns>true</match_historical_patterns>
            <relevance_threshold>0.70</relevance_threshold>
          </context_signature_integration>
          
          <mathematical_assessment>
            <problem_resolution_tracking>true</problem_resolution_tracking>
            <component_weighting>automatic</component_weighting>
            <progress_forecasting>true</progress_forecasting>
            <confidence_scoring>true</confidence_scoring>
          </mathematical_assessment>
          
          <gap_detection_algorithm>
            <context_continuity_analysis>true</context_continuity_analysis>
            <thought_thread_completion>true</thought_thread_completion>
            <task_completion_verification>true</task_completion_verification>
            <echo_pattern_recognition>true</echo_pattern_recognition>
          </gap_detection_algorithm>
        </intelligent_analysis>

        <validation_gates>
          <gate type="context_consistency" severity="medium" />
          <gate type="mathematical_accuracy" severity="high" />
          <gate type="gap_detection_completeness" severity="high" />
          <gate type="background_task_relevance" severity="medium" />
        </validation_gates>

        <success_criteria>Session analysis completed with all variants executed and validation gates passed</success_criteria>
      </cognitive:gate>
    </cognitive:phase>

    <!-- REFLECT PHASE: Learning Integration and Forecasting -->
    <cognitive:phase name="reflect">
      <cognitive:gate name="learning_integration_and_forecasting">
        <description>Integrate session analysis insights into learning system and generate forecasts</description>
        <reflex:learning_capture>
          <target>AI-Intelligence/brain/workflows/feedback-learning/log.yaml</target>
          <pattern_updates>
            <pattern>session_gap_detection_effectiveness</pattern>
            <pattern>background_task_generation_quality</pattern>
            <pattern>mathematical_tracking_accuracy</pattern>
            <pattern>context_signature_matching_precision</pattern>
          </pattern_updates>
          <template>
            <insight>What session analysis approach provided the most valuable gap detection?</insight>
            <innovation>What unconventional pattern matching improved session continuity understanding?</innovation>
            <effectiveness>How accurate were the mathematical progress assessments and forecasts?</effectiveness>
            <improvement>What background task recommendations proved most relevant to user workflow?</improvement>
          </template>
        </reflex:learning_capture>
        <actions>
          <action>Document session analysis effectiveness and accuracy metrics</action>
          <action>Update YAML learning patterns with new session analysis insights</action>
          <action>Generate forecast for next session based on identified patterns</action>
          <action>Capture mathematical problem resolution progress for trend analysis</action>
          <action>Update context signatures for improved future matching</action>
        </actions>
        <success_criteria>Learning integration complete with forecasting data generated</success_criteria>
      </cognitive:gate>
    </cognitive:phase>

  </cognitive:implementation>

  <!-- ADVANCED FEATURES -->
  <advanced_features>
    <cognitive_load_monitoring>
      <track_domains>["task_management", "system_coordination", "analysis_complexity"]</track_domains>
      <stability_threshold>0.75</stability_threshold>
      <overload_prevention>true</overload_prevention>
    </cognitive_load_monitoring>
    
    <cross_session_threading>
      <context_preservation>true</context_preservation>
      <pattern_continuity>true</pattern_continuity>
      <preference_learning>true</preference_learning>
    </cross_session_threading>
    
    <forecasting_integration>
      <completion_estimates>true</completion_estimates>
      <velocity_tracking>true</velocity_tracking>
      <confidence_intervals>true</confidence_intervals>
    </forecasting_integration>
  </advanced_features>

  <!-- ERROR HANDLING -->
  <error_handling>
    <roman_integration>
      <system>roman_error_handling.py</system>
      <fallback_procedures>
        <missing_context>generate_basic_session_analysis</missing_context>
        <yaml_system_unavailable>fallback_to_markdown_patterns</yaml_system_unavailable>
        <mathematical_tracker_error>basic_progress_estimation</mathematical_tracker_error>
      </fallback_procedures>
    </roman_integration>
    
    <gap_detection_fallbacks>
      <context_signature_failure>keyword_based_gap_detection</context_signature_failure>
      <pattern_matching_failure>manual_gap_identification_prompts</pattern_matching_failure>
    </gap_detection_fallbacks>
  </error_handling>

  <!-- QUALITY ASSURANCE -->
  <quality_validation>
    <analysis_accuracy>
      <gap_detection_precision>≥0.80</gap_detection_precision>
      <mathematical_assessment_accuracy>≥0.90</mathematical_assessment_accuracy>
      <background_task_relevance>≥0.75</background_task_relevance>
    </analysis_accuracy>
    
    <learning_integration>
      <pattern_update_success>≥0.85</pattern_update_success>
      <context_signature_generation>≥0.80</context_signature_generation>
      <forecasting_accuracy>≥0.75</forecasting_accuracy>
    </learning_integration>
    
    <user_value_delivery>
      <workflow_continuity_improvement>measurable</workflow_continuity_improvement>
      <task_management_progress>quantified</task_management_progress>
      <background_processing_readiness>validated</background_processing_readiness>
    </user_value_delivery>
  </quality_validation>

</roman_instruction>