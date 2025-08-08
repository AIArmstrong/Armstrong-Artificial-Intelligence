---
description: "Logging Instructions for AAI Roman System v3.5 Supreme Context Logging Engine"
version: 3.5
encoding: UTF-8
command: log
intelligence_profile: [MEMORY, FOUNDATION, REASONING, RESEARCH, ORCHESTRATION]
cognitive_features: [Ambiguity_Intelligence, Temporal_Threading, Reflex_Preparation]
---

# Logging Instructions v3.5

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
    <command>/log</command>
    <command_id>roman.log.v3.5</command_id>
    <cognitive_mode>aware_determinism</cognitive_mode>
    <reflex_key>command/log/cognitive_thread</reflex_key>
    <chronos_coordination>enabled</chronos_coordination>
    <token_optimization>superclaude</token_optimization>
    <pre_task_awareness>smart</pre_task_awareness>
  </ai_meta>
  
  <aware_determinism_flow>
    <phase name="prepare" cognitive_gate="smart_awareness">
      <claude_md_check>
        <trigger>when_considering_external_logging_tools</trigger>
        <condition>if_system_thinks_external_source → check_aai_first</condition>
        <location>/mnt/c/Users/Brandon/AAI/CLAUDE.md</location>
      </claude_md_check>
      <active_learning_check location="/AI-Intelligence/brain/workflows/feedback-learning.md" 
                           search_pattern="log|command/log" />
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
      <primary_agent role="logging_execution" confidence_weight="0.85" agent="athena" />
      <support_agent role="context_research" confidence_weight="0.70" agent="artemis" />
      <review_agent role="quality_validation" confidence_weight="0.60" agent="apollo" />
    </agent_deployment>
    <superclaude_compression>
      <symbols>→ ⇒ ✅ ❌ ⚡ ‖ &</symbols>
      <abbreviations>cfg→configuration, impl→implementation, exec→execution, log→lg</abbreviations>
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
        <search_pattern>log|command/log</search_pattern>
        <apply>historical_insights, innovations, tension_point_awareness, blindspot_prevention</apply>
      </active_learning_check>
    </smart_awareness_protocol>
    <post_execution_capture>
      <timing>immediately_after_execution</timing>
      <location>/AI-Intelligence/brain/workflows/feedback-learning.md</location>
      <template>
        <insight>What surprised you or clarified the logging problem structure?</insight>
        <innovation>What unconventional logging angle improved your output?</innovation>
        <tension_point>What felt ambiguous, risky, or unclear but might hold logging value?</tension_point>
        <blindspot_alert>What logging aspect did you dismiss that might be worth re-checking?</blindspot_alert>
      </template>
    </post_execution_capture>
  </reflex_learning_integration>

  <process_flow>
    
    <step number="1" name="smart_awareness_protocol">
      <step_metadata>
        <prerequisites>
          <logging_target_identified>true</logging_target_identified>
        </prerequisites>
        <validation>contextual</validation>
        <creates>awareness_context</creates>
        <timeout>20_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Execute smart awareness protocol → only check sources when needed
        
        1. IF considering external logging tools → check CLAUDE.md Section 4 first
        2. Search feedback-learning.md for "log" patterns & lessons learned
        3. Check AAI-SYSTEM-ALMANAC.yaml for existing logging solutions
        4. Review brain/standards/ for logging challenge patterns
        5. Apply historical insights & blindspot prevention
        
        VERIFY: Awareness context established with AAI-first approach
        LOG: Smart awareness completed → lessons applied
      </instructions>
    </step>
    
    <step number="2" name="parallel_agent_coordination">
      <step_metadata>
        <prerequisites>
          <awareness_context>established</awareness_context>
        </prerequisites>
        <validation>verified</validation>
        <creates>agent_coordination_plan</creates>
        <timeout>15_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Initialize Chronos parallel agent coordination
        
        1. **Claude spawns agents**: Athena (0.85), Artemis (0.70), Apollo (0.60)
        2. **Chronos coordinates**: Direct handoff communication protocols
        3. Share awareness context across all agents via Chronos
        4. Apply SuperClaude compression → symbols, abbreviations, eliminate redundancy
        5. Establish parallel exec plan → agents work simultaneously
        
        VERIFY: All agents coordinated ‖ shared context & compression active
        LOG: Parallel coordination established → 25-35% token reduction target
      </instructions>
    </step>
    
    <step number="3" name="intelligent_logging_execution">
      <step_metadata>
        <prerequisites>
          <agent_coordination>established</agent_coordination>
          <awareness_context>available</awareness_context>
        </prerequisites>
        <validation>blocking</validation>
        <creates>logging_execution_results</creates>
        <timeout>180_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Execute intelligent logging with parallel agents
        
        **Athena (Primary - 0.85)**: Core logging exec ‖ context analysis, routing decisions, file operations
        **Artemis (Support - 0.70)**: Research patterns ‖ analyze routing options, identify optimal targets  
        **Apollo (Review - 0.60)**: Quality validation ‖ assess routing quality, recommend improvements
        **Chronos**: Coordinate handoffs, compress communication, synthesize results
        
        **Context Analysis & Classification**:
        - Analyze current conversation context & intent
        - Generate intelligent tags using AI classification
        - Determine optimal routing targets from almanac patterns
        - Apply learned routing patterns from feedback-learning.md
        
        **Logging Variants**:
        - **now**: Immediate context logging with auto-routing
        - **queue**: Display queued contradictions & conflicts
        - **status**: Generate comprehensive system dashboard
        - **archive-phase**: Trigger phase completion & archival
        - **analyze-session**: Deep session analysis with insights
        
        **Intelligent Routing**:
        - Apply almanac-driven routing logic
        - Route to appropriate files: Tasks/, brain/workflows/, states/, Projects/
        - Update task states if --sync-tasks flag present
        - Log routing decisions for continuous learning
        
        VERIFY: Logging completed ✅ routing quality validated
        LOG: Logging exec completed → context captured & routed
      </instructions>
    </step>
    
    <step number="4" name="routing_analysis_and_optimization">
      <step_metadata>
        <prerequisites>
          <logging_execution>completed</logging_execution>
        </prerequisites>
        <validation>verified</validation>
        <creates>comprehensive_routing_analysis</creates>
        <timeout>60_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Analyze routing decisions & generate optimization insights
        
        **Routing Analysis**:
        - Comprehensive routing success status with accuracy metrics
        - Context categorization effectiveness → identify misrouted items
        - Routing conflict detection → contradiction identification
        - Quality assessment → routing relevance scoring & trend analysis
        
        **Optimization Recommendations**:
        - Specific improvements for routing accuracy & context capture
        - New routing patterns based on session analysis
        - Contradiction queue resolution strategies
        - Best practices application from AAI standards
        
        **SuperClaude Compressed Output**:
        - Use symbols: → ⇒ ✅ ❌ ⚡ for clear status indication
        - Abbreviate: cfg, impl, exec, lg to reduce token usage
        - Eliminate verbose status updates → focus on actionable insights
        
        VERIFY: Analysis complete ✅ routing optimization actionable
        LOG: Routing analysis completed → comprehensive insights generated
      </instructions>
    </step>
    
    <step number="5" name="wisdom_integration_and_learning">
      <step_metadata>
        <prerequisites>
          <routing_analysis>completed</routing_analysis>
        </prerequisites>
        <validation>verified</validation>
        <creates>learning_capture</creates>
        <timeout>10_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Capture wisdom & integrate learning for future logging
        
        1. **Reflex Notes Capture**:
           - Insight: What surprised you about logging patterns or routing decisions?
           - Innovation: What unconventional logging approach improved outcomes?
           - Tension Point: What ambiguous routing aspect might hold value?
           - Blindspot Alert: What logging consideration was dismissed but worth re-checking?
        
        2. **Pattern Documentation**:
           - Update feedback-learning.md with logging lessons learned
           - Document successful routing patterns in brain/standards/
           - Identify logging anti-patterns for future prevention
        
        3. **Cognitive Enhancement**:
           - Apply Ambiguity Intelligence → capture decision tensions in routing
           - Use Temporal Threading → integrate historical logging patterns
           - Enable Reflex Preparation → adaptive logging logic for next execution
        
        VERIFY: Learning captured ✅ patterns documented for future improvement
        LOG: Wisdom integration completed → logging intelligence enhanced
      </instructions>
    </step>
    
  </process_flow>

</roman_instruction>

<!-- Error Recovery Framework -->
<error_recovery>
  <error_category name="logging_execution_failure">
    <triggers>
      File permission issues
      Routing target unavailable
      Context analysis failures  
      Almanac access problems
    </triggers>
    <recovery_actions>
      1. Retry logging with alternative routing targets
      2. Fall back to default logging locations
      3. Apply learned patterns from feedback-learning.md
      4. Use basic logging without intelligent routing
      5. If unresolvable → escalate with detailed failure analysis
    </recovery_actions>
    <escalation_threshold>2_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="agent_coordination_failure">
    <triggers>
      Chronos coordination issues
      Agent communication failures
      Parallel execution conflicts
      Token optimization failures
    </triggers>
    <recovery_actions>
      1. Fall back to sequential agent execution
      2. Reduce SuperClaude compression level
      3. Apply direct agent communication without Chronos
      4. Use basic logging without parallel coordination
      5. Document coordination issues for framework improvement
    </recovery_actions>
    <escalation_threshold>1_attempt</escalation_threshold>
  </error_category>
</error_recovery>

<!-- Quality Assurance Framework -->
<quality_assurance>
  <logging_quality_gates>
    <gate name="routing_accuracy">
      <validation>Context routing accuracy meets AAI standards</validation>
      <threshold>routing_accuracy >= 90%</threshold>
      <tools>Intelligent classification, pattern matching</tools>
    </gate>
    
    <gate name="context_completeness">
      <validation>Context capture completeness meets requirements from CLAUDE.md</validation>
      <threshold>context_coverage >= 95% (key insights, decisions, outcomes)</threshold>
      <tools>Context analyzer, completeness detector</tools>
    </gate>
    
    <gate name="parallel_efficiency">
      <validation>Parallel execution performance within targets</validation>
      <threshold>execution_speed_improvement >= 2x</threshold>
      <tools>Performance profiler, parallel coordination analyzer</tools>
    </gate>
    
    <gate name="token_optimization">
      <validation>SuperClaude compression effectiveness</validation>
      <threshold>token_reduction >= 25%</threshold>
      <tools>Token usage monitor, compression analyzer</tools>
    </gate>
  </logging_quality_gates>
</quality_assurance>