---
description: "Testing Instructions for AAI Roman System v3.5 Parallel Testing Engine"
version: 3.5
encoding: UTF-8
command: test
intelligence_profile: [MEMORY, FOUNDATION, REASONING, RESEARCH, ORCHESTRATION]
cognitive_features: [Ambiguity_Intelligence, Temporal_Threading, Reflex_Preparation]
---

# Testing Instructions v3.5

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
    <command>/test</command>
    <command_id>roman.test.v3.5</command_id>
    <cognitive_mode>aware_determinism</cognitive_mode>
    <reflex_key>command/test/cognitive_thread</reflex_key>
    <chronos_coordination>enabled</chronos_coordination>
    <token_optimization>superclaude</token_optimization>
    <pre_task_awareness>smart</pre_task_awareness>
  </ai_meta>
  
  <aware_determinism_flow>
    <phase name="prepare" cognitive_gate="smart_awareness">
      <claude_md_check>
        <trigger>when_considering_external_testing_frameworks</trigger>
        <condition>if_system_thinks_external_source → check_aai_first</condition>
        <location>/mnt/c/Users/Brandon/AAI/CLAUDE.md</location>
      </claude_md_check>
      <active_learning_check location="/AI-Intelligence/brain/workflows/feedback-learning.md" 
                           search_pattern="test|command/test" />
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
      <primary_agent role="test_execution" confidence_weight="0.85" agent="hephaestus" />
      <support_agent role="test_research" confidence_weight="0.70" agent="artemis" />
      <review_agent role="quality_validation" confidence_weight="0.60" agent="athena" />
    </agent_deployment>
    <superclaude_compression>
      <symbols>→ ⇒ ✅ ❌ ⚡ ‖ &</symbols>
      <abbreviations>cfg→configuration, impl→implementation, exec→execution, test→tst</abbreviations>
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
        <search_pattern>test|command/test</search_pattern>
        <apply>historical_insights, innovations, tension_point_awareness, blindspot_prevention</apply>
      </active_learning_check>
    </smart_awareness_protocol>
    <post_execution_capture>
      <timing>immediately_after_execution</timing>
      <location>/AI-Intelligence/brain/workflows/feedback-learning.md</location>
      <template>
        <insight>What surprised you or clarified the testing problem structure?</insight>
        <innovation>What unconventional testing angle improved your output?</innovation>
        <tension_point>What felt ambiguous, risky, or unclear but might hold testing value?</tension_point>
        <blindspot_alert>What testing aspect did you dismiss that might be worth re-checking?</blindspot_alert>
      </template>
    </post_execution_capture>
  </reflex_learning_integration>

  <process_flow>
    
    <step number="1" name="smart_awareness_protocol">
      <step_metadata>
        <prerequisites>
          <test_target_identified>true</test_target_identified>
        </prerequisites>
        <validation>contextual</validation>
        <creates>awareness_context</creates>
        <timeout>20_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Execute smart awareness protocol → only check sources when needed
        
        1. IF considering external testing frameworks → check CLAUDE.md Section 3 first
        2. Search feedback-learning.md for "test" patterns & lessons learned
        3. Check AAI-SYSTEM-ALMANAC.yaml for existing testing solutions
        4. Review brain/standards/ for testing challenge patterns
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
        
        1. **Claude spawns agents**: Hephaestus (0.85), Artemis (0.70), Athena (0.60)
        2. **Chronos coordinates**: Direct handoff communication protocols
        3. Share awareness context across all agents via Chronos
        4. Apply SuperClaude compression → symbols, abbreviations, eliminate redundancy
        5. Establish parallel exec plan → agents work simultaneously
        
        VERIFY: All agents coordinated ‖ shared context & compression active
        LOG: Parallel coordination established → 25-35% token reduction target
      </instructions>
    </step>
    
    <step number="3" name="comprehensive_testing_execution">
      <step_metadata>
        <prerequisites>
          <agent_coordination>established</agent_coordination>
          <awareness_context>available</awareness_context>
        </prerequisites>
        <validation>blocking</validation>
        <creates>test_execution_results</creates>
        <timeout>300_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Execute comprehensive testing with parallel agents
        
        **Hephaestus (Primary - 0.85)**: Core test exec ‖ discover tests, run frameworks, validate results
        **Artemis (Support - 0.70)**: Research test patterns ‖ analyze coverage, identify gaps  
        **Athena (Review - 0.60)**: Quality validation ‖ assess reliability, recommend improvements
        **Chronos**: Coordinate handoffs, compress communication, synthesize results
        
        **Test Discovery & Categorization**:
        - Scan target directories → test files & suites
        - Identify frameworks (pytest, jest, cargo test, etc.)
        - Categorize by type: unit, integration, e2e, performance, security
        - Map dependencies & infrastructure requirements
        
        **Parallel Test Execution**:
        - Execute tests with appropriate cfg & environment setup
        - Monitor results ‖ collect comprehensive metrics
        - Apply AAI testing standards → expected use, edge cases, failure scenarios
        - Generate structured reports with improvement recommendations
        
        VERIFY: Testing completed ✅ quality validation passed
        LOG: Test exec completed → results ready for analysis
      </instructions>
    </step>
    
    <step number="4" name="results_analysis_and_recommendations">
      <step_metadata>
        <prerequisites>
          <test_execution>completed</test_execution>
        </prerequisites>
        <validation>verified</validation>
        <creates>comprehensive_test_analysis</creates>
        <timeout>60_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Analyze results & generate actionable recommendations
        
        **Test Results Analysis**:
        - Comprehensive pass/fail status with performance metrics
        - Coverage analysis → gap identification & improvement opportunities
        - Flaky test identification → stability recommendations
        - Quality assessment → reliability scoring & trend analysis
        
        **Recommendations Generation**:
        - Specific improvements for test coverage & reliability
        - Optimization strategies → execution performance & maintainability
        - New test cases based on gap analysis
        - Best practices application from AAI standards
        
        **SuperClaude Compressed Output**:
        - Use symbols: → ⇒ ✅ ❌ ⚡ for clear status indication
        - Abbreviate: cfg, impl, exec to reduce token usage
        - Eliminate verbose status updates → focus on actionable insights
        
        VERIFY: Analysis complete ✅ recommendations actionable
        LOG: Results analysis completed → comprehensive insights generated
      </instructions>
    </step>
    
    <step number="5" name="wisdom_integration_and_learning">
      <step_metadata>
        <prerequisites>
          <test_analysis>completed</test_analysis>
        </prerequisites>
        <validation>verified</validation>
        <creates>learning_capture</creates>
        <timeout>10_seconds</timeout>
      </step_metadata>
      <instructions>
        ACTION: Capture wisdom & integrate learning for future testing
        
        1. **Reflex Notes Capture**:
           - Insight: What surprised you about testing patterns or results?
           - Innovation: What unconventional testing approach improved outcomes?
           - Tension Point: What ambiguous testing aspect might hold value?
           - Blindspot Alert: What testing consideration was dismissed but worth re-checking?
        
        2. **Pattern Documentation**:
           - Update feedback-learning.md with testing lessons learned
           - Document successful testing patterns in brain/standards/
           - Identify testing anti-patterns for future prevention
        
        3. **Cognitive Enhancement**:
           - Apply Ambiguity Intelligence → capture decision tensions in testing
           - Use Temporal Threading → integrate historical testing patterns
           - Enable Reflex Preparation → adaptive testing logic for next execution
        
        VERIFY: Learning captured ✅ patterns documented for future improvement
        LOG: Wisdom integration completed → testing intelligence enhanced
      </instructions>
    </step>
    
  </process_flow>

</roman_instruction>

<!-- Error Recovery Framework -->
<error_recovery>
  <error_category name="test_execution_failure">
    <triggers>
      Test framework failures
      Environment setup issues
      Test dependency problems  
      Infrastructure failures
    </triggers>
    <recovery_actions>
      1. Retry test exec with alternative cfg
      2. Rebuild test environment & dependencies
      3. Apply learned patterns from feedback-learning.md
      4. Fall back to subset testing with critical tests only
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
      4. Use basic testing without parallel coordination
      5. Document coordination issues for framework improvement
    </recovery_actions>
    <escalation_threshold>1_attempt</escalation_threshold>
  </error_category>
</error_recovery>

<!-- Quality Assurance Framework -->
<quality_assurance>
  <testing_quality_gates>
    <gate name="test_reliability">
      <validation>Test execution reliability meets AAI standards</validation>
      <threshold>test_reliability >= 95%</threshold>
      <tools>Docker integration, comprehensive coverage analysis</tools>
    </gate>
    
    <gate name="coverage_adequacy">
      <validation>Test coverage meets minimum requirements from CLAUDE.md</validation>
      <threshold>coverage >= 90% (expected use, edge cases, failure scenarios)</threshold>
      <tools>Coverage analyzer, gap detector</tools>
    </gate>
    
    <gate name="parallel_efficiency">
      <validation>Parallel execution performance within targets</validation>
      <threshold>execution_speed_improvement >= 3x</threshold>
      <tools>Performance profiler, parallel coordination analyzer</tools>
    </gate>
    
    <gate name="token_optimization">
      <validation>SuperClaude compression effectiveness</validation>
      <threshold>token_reduction >= 25%</threshold>
      <tools>Token usage monitor, compression analyzer</tools>
    </gate>
  </testing_quality_gates>
</quality_assurance>
</roman_instruction>