---
description: "Enhanced v3.5 Analysis Instructions with Parallel Agent Coordination"
version: 3.5
encoding: UTF-8
command: analyze 
intelligence_profile: [MEMORY, HYBRID_RAG, REASONING, RESEARCH, FOUNDATION]
creative_cortex_profile: [Code_Health_Timeline, Bug_DNA_Pattern_Mining, Multi_Perspective_Synthesis, Ecosystem_Aware_Integration, Modular_Risk_Ledger]
chronos_coordination: enabled
token_optimization: superclaude
pre_task_awareness: smart
---

# Analysis Instructions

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
    <command>/analyze</command>
    <command_id>roman.analyze.v3.5</command_id>
    <cognitive_mode>aware_determinism</cognitive_mode>
    <reflex_key>command/analyze/cognitive_thread</reflex_key>
    <chronos_coordination>enabled</chronos_coordination>
    <token_optimization>superclaude</token_optimization>
    <pre_task_awareness>smart</pre_task_awareness>
  </ai_meta>
  
  <aware_determinism_flow>
    <phase name="prepare" cognitive_gate="pre_task_awareness">
      <claude_md_check required="true" />
      <active_learning_check location="/AI-Intelligence/brain/workflows/feedback-learning.md" 
                           search_pattern="analyze|command/analyze" />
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
        <search_pattern>analyze|command/analyze</search_pattern>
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

<process_flow>

<step number="1" name="prepare_phase" cognitive_gate="pre_task_awareness">
  <step_metadata>
    <prerequisites>
      <claude_md_check>smart</claude_md_check>
      <active_learning_check>mandatory</active_learning_check>
      <almanac_verification>mandatory</almanac_verification>
      <standards_reference>mandatory</standards_reference>
    </prerequisites>
    <validation>blocking</validation>
    <creates>awareness_context</creates>
    <timeout>45_seconds</timeout>
  </step_metadata>
  
  <prerequisite_validation>
    <check name="claude_md_loaded">
      <condition>memory.claude_md_content != null</condition>
      <error_template>
        BLOCKING ERROR: Claude.md must be loaded before analysis execution.
        
        Required Actions:
        1. Read /mnt/c/Users/Brandon/AAI/brain/Claude.md
        2. Load brain/standards/command-protocols.md
        3. Load brain/standards/intelligence-defaults.md
        4. Confirm system readiness before proceeding
        
        This is a BLOCKING validation execution cannot continue.
      </error_template>
    </check>
    
    <check name="standards_loaded">
      <condition>standards.command_protocols_loaded == true</condition>
      <error_template>
        BLOCKING ERROR: Analysis standards must be loaded before execution.
        
        Required Actions:
        1. Load brain/standards/command-protocols.md
        2. Load brain/standards/validation-gates.md
        3. Load brain/standards/error-templates.md
        4. Initialize smart module loading protocol
        
        Standards ensure consistent analysis quality and proper validation placement.
      </error_template>
    </check>
    
    <check name="dashboard_current">
      <condition>dashboards.last_update &lt; 5_minutes</condition>
      <error_template>
        BLOCKING ERROR: Dashboard must be current before new analysis task.
        
        Required Action:
        1. Update /mnt/c/Users/Brandon/AAI/dashboards/status.md
        2. Log current analysis task initiation
        3. Confirm dashboard reflects current state
        
        Dashboard currency prevents task coordination issues.
      </error_template>
    </check>
    
    <check name="analysis_target_validated">
      <condition>analysis_target != null &amp;&amp; target_accessible == true</condition>
      <error_template>
        BLOCKING ERROR: Analysis target must be specified and accessible.
        
        Required Actions:
        1. Validate analysis target exists and is accessible
        2. Check permissions for target files/directories
        3. Confirm target scope is appropriate for analysis
        4. Initialize target context and metadata
        
        Analysis requires valid and accessible target.
      </error_template>
    </check>
  </prerequisite_validation>
  
  <instructions>
    ACTION: Execute v3.5 prepare phase with comprehensive pre-task awareness
    
    1. **Smart CLAUDE.md Check**: Only when system thinks AAI reference needed
    2. **Active Learning Check**: Search feedback-learning.md for "analyze" patterns
    3. **Almanac Verification**: Check existing solutions in AAI-SYSTEM-ALMANAC.yaml
    4. **Standards Reference**: Review brain/standards/ for similar challenge patterns
    5. **Context Integration**: Merge awareness insights into analysis context
    
    VERIFY: Pre-task awareness complete → preparation phase validated
    LOG: Prepare phase completed → awareness context established
    CHRONOS_UPDATE: "Pre-task awareness complete → parallel coordination ready"
  </instructions>
</step>

<step number="2" name="validate_phase" cognitive_gate="truth_assessment">
  <step_metadata>
    <prerequisites>
      system_initialized: true
      standards_loaded: true
    </prerequisites>
    <validation>verified</validation>
    <creates>intelligence_context</creates>
    <timeout>45_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Activate analysis intelligence layers with Roman reliability
    
    1. **MEMORY Layer Activation**:
       Recall successful analysis patterns and strategies from previous projects
       - Load anti-patterns and analysis failure modes for avoidance
       - Remember codebase-specific patterns and architectural styles
       Track effectiveness of analysis recommendations and improvements
    
    2. **HYBRID_RAG Layer Activation**:
       Initialize industry benchmark cross-referencing capabilities
       Load security databases (CVE, OWASP, security advisories)
       - Prepare pattern libraries for code patterns and anti-patterns
       - Enable documentation integration for framework-specific analysis
    
    3. **REASONING Layer Activation**:
       Initialize step-by-step analysis logic with confidence scoring
       Prepare analytical reasoning chains for complex issue breakdown
       Enable impact assessment and priority analysis capabilities
       Load solution generation algorithms for actionable remediation
    
    4. **RESEARCH Layer Activation**:
       Initialize real-time vulnerability scanning and research
       Prepare framework update monitoring and breaking change detection
       Enable best practice evolution tracking and industry standard monitoring
       Load tool effectiveness research for analysis technique optimization
    
    5. **FOUNDATION Layer Activation**:
       Initialize 95% quality standard enforcement across all analysis
       Prepare consistency checking for codebase patterns and standards
       Enable compliance validation for regulatory and security requirements
       Load architectural coherence validation and pattern verification
    
    VERIFY: All intelligence layers activated and responding correctly
    LOG: Intelligence activation completed analysis intelligence ready
    DASHBOARD_UPDATE: "Intelligence layers activated comprehensive analysis ready"
  </instructions>
</step>

<step number="3" name="recall_phase" cognitive_gate="pattern_recognition">
  <step_metadata>
    <prerequisites>
      intelligence_activated: true
      analysis_target_validated: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>analysis_scope</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Assess analysis scope and determine specialized agent requirements
    
    1. **Target Analysis**:
       Analyze target files, directories, or projects for complexity assessment
       Determine codebase size, structure, and technology stack
       Identify programming languages, frameworks, and dependencies
       Assess architectural patterns and design approaches used
    
    2. **Scope Determination**:
       Define analysis scope (file, module, system, ecosystem, organization)
       Determine analysis focus (quality, security, performance, architecture, comprehensive)
       Assess analysis depth requirements (quick, deep, supreme, predictive)
       Identify specialized analysis areas requiring expert agents
    
    3. **Agent Requirement Assessment**:
       Determine required specialized agents based on focus area:
         * Code Quality Agent for quality-focused analysis
         * Security Analysis Agent for security and OWASP compliance
         * Performance Agent for performance and scalability analysis
         * Architecture Agent for system design and structure analysis
         * Integration Test Agent for component interaction analysis
    
    4. **Analysis Strategy Planning**:
       Plan multi-agent coordination strategy with rate limiting
       Design batch processing approach (max 2 agents concurrent)
       Plan error recovery and retry mechanisms (up to 3 attempts)
       Design chunked output strategy for large results (10KB chunks)
    
    VERIFY: Analysis scope clearly defined and agent strategy planned
    LOG: Analysis scope assessment completed specialized agent strategy ready
    DASHBOARD_UPDATE: "Analysis scope assessed multi-agent strategy prepared"
  </instructions>
</step>

<step number="4" name="coordinate_phase" cognitive_gate="parallel_orchestration" chronos="true">
  <step_metadata>
    <prerequisites>
      analysis_scope_defined: true
      intelligence_layers_active: true
    </prerequisites>
    <validation>verified</validation>
    <creates>creative_cortex_context</creates>
    <timeout>30_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Activate creative cortex innovations for supreme analysis capability
    
    1. **Code Health Timeline Activation**:
       Initialize predictive debt analysis with temporal tracking
       Prepare visual timeline showing code health evolution
       Enable maintenance forecasting and quality trajectory analysis
       Load debt prediction algorithms for future accumulation assessment
    
    2. **Bug DNA Pattern Mining Activation**:
       Initialize genetic pattern recognition for bug fingerprinting
       - Prepare cross-repository analysis for similar pattern detection
       Enable evolution tracking for bug pattern mutation analysis
       - Load proactive detection algorithms for pre-manifestation alerts
    
    3. **Multi-Perspective Synthesis Activation**:
       Initialize architect viewpoint for system design analysis
       Prepare security viewpoint for threat modeling perspective
       Enable performance viewpoint for scalability assessment
       Load consensus building algorithms for balanced recommendations
    
    4. **Ecosystem-Aware Integration Activation**:
       Initialize organizational consistency scoring across repositories
       Prepare benchmark comparison against industry standards
       - Enable pattern propagation identification for organization-wide adoption
       Load deviation analysis for significant pattern variance detection
    
    5. **Modular Risk Ledger Activation**:
       Initialize persistent risk scoring for each module/component
       Prepare priority feeding mechanisms for task/implement integration
       Enable risk evolution tracking over time and modifications
       Load impact mapping for risk relationships and dependencies
    
    VERIFY: All creative cortex innovations activated and ready
    LOG: Creative cortex activation completed supreme analysis capabilities ready
    DASHBOARD_UPDATE: "Creative cortex activated supreme analysis innovations ready"
  </instructions>
</step>

<step number="5" name="execute_phase" cognitive_gate="parallel_execution">
  <step_metadata>
    <prerequisites>
      analysis_scope_defined: true
      creative_cortex_active: true
      rate_limiting_configured: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>specialized_agents</creates>
    <timeout>120_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Deploy specialized analysis agents with rate limiting and coordination
    
    1. **Agent Deployment Strategy**:
       Deploy agents based on focus area requirements:
         * **quality**: Code Quality + Architecture agents
         * **security**: Security Analysis + Code Quality agents
         * **performance**: Performance + Architecture agents
         * **architecture**: Architecture + Integration agents
         * **comprehensive**: All specialized agents
    
    2. **Rate Limiting Implementation**:
       Implement exponential backoff (1s to 60s delays) to prevent API 529 errors
       Configure batch processing with maximum 2 agents concurrent
       Enable retry logic with up to 3 attempts per failed agent
       Implement tool sequence validation for proper tool_use/tool_result pairing
    
    3. **Ottomator Agent Deployment via OpenRouter** (EFFICIENT - 90% Token Savings):
       ```python
       # CORRECT: Use existing Roman system infrastructure
       from roman_agent_mapper import get_command_agents, create_openrouter_agent_specs
       from roman_openrouter_bridge import batch_spawn_openrouter_agents, get_openrouter_bridge
       
       # Get optimal agents for /analyze command with focus tags
       focus_tags = ["#security", "#architecture", "#performance"] # Based on user args
       agent_specs = create_openrouter_agent_specs("/analyze")
       
       # Deploy agents efficiently via OpenRouter API (NOT Task tool calls)
       bridge = get_openrouter_bridge()
       agent_results = bridge.batch_spawn_agents(agent_specs, concurrent_limit=2)
       
       # Synthesize results from multiple agents
       synthesis = bridge.synthesize_agent_results(agent_results)
       
       print(f"🚀 Analysis completed by {synthesis['successful_agents']} agents")
       print(f"⚡ Token savings: {synthesis['tokens_saved']} tokens")
       print(f"🧠 Agents deployed: {', '.join([r.agent_name for r in agent_results])}")
       ```
       
       **SOPHISTICATED AGENTS AUTOMATICALLY MAPPED**: 
       foundational-rag-agent: RAG-based architecture analysis (95% confidence)
       agentic-rag-knowledge-graph: Security pattern analysis (92% confidence) 
       pydantic-ai-advanced-researcher: Performance research (90% confidence)
       r1-distill-rag: Quality assessment with R1 reasoning (91% confidence)
       tech-stack-expert: Architectural expertise and decisions (90% confidence)
       
       **FERRARI IN GEAR**: Real OpenRouter API calls to 60+ ottomator-agents, achieving 90%+ token savings vs Task tool usage.
    
    4. **Anthropic Documentation Integration**:
       Reference official docs for tool use patterns and best practices
       Apply prompt engineering guidelines for agent instruction
       Use model documentation for optimal agent assignment
       Follow error handling patterns from official API documentation
    
    5. **Progress Monitoring Setup**:
       Initialize batch progress tracking (current batch X/Y with agent count)
       Enable individual agent status monitoring with focus area reporting
       Setup completion statistics tracking for success/failure counts
       Configure time indicators for wait times between batches
    
    VERIFY: All specialized agents deployed with proper coordination
    LOG: Multi-agent deployment completed specialized analysis agents active
    DASHBOARD_UPDATE: "Specialized agents deployed multi-agent analysis initiated"
  </instructions>
</step>

<step number="6" name="reflect_phase" cognitive_gate="wisdom_integration">
  <step_metadata>
    <prerequisites>
      agents_deployed: true
      rate_limiting_active: true
      coordination_established: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>analysis_results</creates>
    <timeout>600_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Execute parallel analysis with intelligent coordination and error recovery
    
    1. **Multi-Layer Analysis Protocol**:
       - **Level 1**: SuperClaude specialized analysis with expert personas
       - **Level 2**: AI-enhanced pattern recognition from Anthropic documentation
       - **Level 3**: Cross-component integration analysis and dependency mapping
       - **Level 4**: Quality threshold validation against 95% standard
    
    2. **Parallel Analysis Execution**:
       Execute agents in batches with rate limiting (max 2 concurrent)
       Monitor tool_use/tool_result pairing for proper sequence handling
       - Apply exponential backoff for API 529 error handling (1s-60s delays)
       Implement automatic retry with backoff for failed agents (max 3 retries)
    
    3. **Real-Time Analysis Coordination**:
       Coordinate findings from multiple specialized agents simultaneously
       Share context and discoveries between agents for enhanced analysis
       Apply creative cortex innovations to analysis results:
         * Code Health Timeline for temporal analysis
         * Bug DNA Pattern Mining for proactive issue detection
         * Multi-Perspective Synthesis for balanced viewpoints
         * Ecosystem Integration for consistency analysis
         * Risk Ledger for priority scoring
    
    4. **Quality Validation and Enhancement**:
       Apply 95% quality threshold across all findings and recommendations
       Validate consistency of findings across different agent perspectives
       - Cross-reference findings with industry benchmarks and best practices
       Generate confidence scores for each finding and recommendation
    
    5. **Progress Monitoring and Reporting**:
       Track batch progress and individual agent completion status
       - Monitor success/failure counts and provide real-time updates
       Handle agent failures gracefully with retry mechanisms
       Provide time estimates and wait time indicators between batches
    
    VERIFY: Parallel analysis completed with all agents reporting results
    LOG: Parallel analysis execution completed comprehensive results ready
    DASHBOARD_UPDATE: "Parallel analysis completed comprehensive findings ready"
  </instructions>
</step>

<step number="7" name="findings_synthesis_and_analysis">
  <step_metadata>
    <prerequisites>
      parallel_analysis_completed: true
      creative_cortex_active: true
      quality_validation_passed: true
    </prerequisites>
    <validation>verified</validation>
    <creates>synthesized_findings</creates>
    <timeout>180_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Synthesize findings from multiple agents with creative cortex innovations
    
    1. **Multi-Agent Finding Synthesis**:
       Combine findings from all specialized agents into comprehensive analysis
       Resolve conflicts and inconsistencies between different agent perspectives
       - Apply Multi-Perspective Synthesis for balanced recommendations
       Generate consensus findings with confidence scoring
    
    2. **Creative Cortex Enhancement**:
       Apply Code Health Timeline for predictive debt analysis and visualization
       Use Bug DNA Pattern Mining for genetic pattern recognition and proactive alerts
       - Implement Ecosystem-Aware Integration for organizational consistency scoring
       Generate Modular Risk Ledger entries for persistent risk tracking
    
    3. **Predictive Analysis Application**:
       Generate predictions for future technical debt accumulation
       Identify potential bugs before they manifest using pattern recognition
       Assess maintenance effort and timeline forecasting
       Create risk evolution projections over time
    
    4. **Industry Benchmark Integration**:
       Compare findings against industry standards and best practices
       Benchmark code quality metrics against organizational norms
       Identify deviations from established patterns and conventions
       Generate recommendations for alignment with industry standards
    
    5. **Actionable Insight Generation**:
       Convert analysis findings into specific, actionable recommendations
       Prioritize recommendations based on risk scores and business impact
       Generate remediation strategies with clear implementation steps
       Provide time estimates and resource requirements for fixes
    
    VERIFY: All findings synthesized with actionable insights generated
    LOG: Findings synthesis completed actionable insights ready
    DASHBOARD_UPDATE: "Analysis synthesis completed actionable insights generated"
  </instructions>
</step>

<step number="8" name="comprehensive_reporting">
  <step_metadata>
    <prerequisites>
      findings_synthesized: true
      actionable_insights_generated: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>comprehensive_report</creates>
    <timeout>120_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Generate comprehensive analysis report with structured findings
    
    1. **Report Structure Generation**:
       Create executive summary with key findings and recommendations
       Generate detailed findings sections organized by analysis area
       Include confidence scores and priority levels for each finding
       Add visual elements for Code Health Timeline and risk assessments
    
    2. **Multi-Format Output Generation**:
       Generate text format for immediate consumption and review
       Create JSON format for programmatic consumption and integration
       Include timeline format for Code Health Timeline visualization
       Generate dashboard format for executive overview and metrics
    
    3. **Chunked Output Processing**:
       Break large results into 10KB manageable chunks for stable delivery
       Ensure proper chunk sequencing and reconstruction capabilities
       Handle output formatting across chunk boundaries
       Maintain report integrity across chunked delivery
    
    4. **Quality Assurance and Validation**:
       Validate report completeness and accuracy against analysis findings
       Check consistency of recommendations and priority assignments
       Verify actionable insights are specific and implementable
       Ensure confidence scores and risk assessments are properly calibrated
    
    5. **Integration and Handoff Preparation**:
       Prepare findings for integration with task and implement commands
       Generate Risk Ledger entries for persistent tracking
       - Create follow-up task recommendations with priority ordering
       Document analysis artifacts for future reference and comparison
    
    VERIFY: Comprehensive report generated with all required formats
    LOG: Comprehensive reporting completed analysis ready for delivery
    DASHBOARD_UPDATE: "Comprehensive report generated analysis complete"
  </instructions>
</step>

<step number="9" name="checkpoint_and_resume_management">
  <step_metadata>
    <prerequisites>
      analysis_in_progress: true
    </prerequisites>
    <validation>verified</validation>
    <creates>checkpoint_state</creates>
    <timeout>30_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Manage analysis checkpoints and resume functionality
    
    1. **Checkpoint State Management**:
       Save analysis progress automatically at each major step
       Store agent deployment state and completion status
       Preserve findings and synthesis progress for recovery
       Maintain rate limiting state and retry counters
    
    2. **Resume Capability Implementation**:
       Enable --resume flag for continuing interrupted analyses
       Restore analysis state from last successful checkpoint
       Resume only failed or pending agents to avoid duplication
       Maintain analysis context and configuration across resume
    
    3. **State Recovery Mechanisms**:
       Validate checkpoint integrity before resume operations
       Handle partial analysis results and incomplete agent runs
       Restore creative cortex state and accumulated insights
       Recover rate limiting state and backoff timers
    
    4. **Progress Preservation**:
       Preserve completed agent findings and synthesis results
       Maintain analysis metadata and configuration settings
       Store intermediate creative cortex outputs and predictions
       Keep track of failed agents and error conditions for retry
    
    VERIFY: Checkpoint system operational and resume capability ready
    LOG: Checkpoint and resume management active analysis recovery enabled
    DASHBOARD_UPDATE: "Checkpoint system active analysis recovery enabled"
  </instructions>
</step>

<step number="10" name="completion_and_delivery">
  <step_metadata>
    <prerequisites>
      comprehensive_report_generated: true
      quality_validation_passed: true
    </prerequisites>
    <validation>verified</validation>
    <creates>analysis_deliverables</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Complete analysis and deliver comprehensive results
    
    1. **Final Validation and Quality Check**:
       Validate all analysis findings meet 95% quality standard
       Check completeness of recommendations and actionable insights
       Verify Risk Ledger entries are properly formatted and scored
       Confirm Code Health Timeline predictions are calibrated
    
    2. **Deliverable Package Creation**:
       Create comprehensive analysis report in requested formats
       Include visual timeline for Code Health Timeline findings
       Package Risk Ledger entries for persistent tracking
       Generate executive summary for stakeholder communication
    
    3. **Integration Preparation**:
       Prepare findings for integration with project management systems
       Generate task recommendations with priority ordering
       Create implementation roadmap based on risk assessments
       - Document follow-up analysis recommendations and schedules
    
    4. **Knowledge Preservation**:
       Update analysis memory with successful patterns and insights
       Store Bug DNA patterns for future proactive detection
       Archive analysis artifacts for comparative analysis
       Update organizational consistency baselines
    
    5. **Final Dashboard Update and Completion**:
       Update dashboard with analysis completion and summary
       Log final analysis metrics and success indicators
       Archive analysis state for future reference
       Provide clear next steps and recommendations
    
    VERIFY: Analysis completed successfully with all deliverables ready
    LOG: Analysis completion and delivery successful all artifacts delivered
    DASHBOARD_UPDATE: "Analysis completed successfully comprehensive findings delivered"
  </instructions>
</step>

</process_flow>

<!-- Error Recovery Framework -->
<error_recovery>
  <error_category name="agent_deployment_failure">
    <triggers>
      Agent initialization failures
      Rate limiting exceeded
      Tool coordination errors
      Resource allocation failures
    </triggers>
    <recovery_actions>
      1. Apply exponential backoff and retry agent deployment
      2. Reduce concurrent agent count and retry batch
      3. Switch to alternative agent configuration
      4. Fall back to single-agent analysis mode
      5. If unresolvable, escalate with detailed agent status
    </recovery_actions>
    <escalation_threshold>3_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="analysis_quality_failure">
    <triggers>
      Analysis results below 95% quality threshold
      Inconsistent findings across agents
      Low confidence scores in recommendations
      Missing actionable insights
    </triggers>
    <recovery_actions>
      1. Re-run analysis with enhanced quality gates
      2. Deploy additional specialized agents for validation
      3. Apply stricter consensus requirements for findings
      4. Enhance creative cortex analysis for better insights
      5. Request manual review if quality cannot be achieved
    </recovery_actions>
    <escalation_threshold>2_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="synthesis_failure">
    <triggers>
      Agent finding conflicts cannot be resolved
      Creative cortex innovations fail to generate insights
      Risk scoring inconsistencies
      Timeline prediction failures
    </triggers>
    <recovery_actions>
      1. Apply alternative synthesis algorithms
      2. Weight agent findings by confidence scores
      3. Use conservative risk assessment approach
      4. Generate simplified timeline without predictions
      5. Provide raw findings with synthesis limitations noted
    </recovery_actions>
    <escalation_threshold>2_attempts</escalation_threshold>
  </error_category>
</error_recovery>

<!-- Quality Assurance Framework -->
<quality_assurance>
  <analysis_quality_gates>
    <gate name="finding_accuracy">
      <validation>All findings verified with high confidence</validation>
      <threshold>confidence_score >= 85%</threshold>
      <tools>Multi-agent validation, Cross-reference verification</tools>
    </gate>
    
    <gate name="recommendation_actionability">
      <validation>All recommendations include specific actions</validation>
      <threshold>actionable_recommendations >= 95%</threshold>
      <tools>Actionability analyzer, Implementation feasibility checker</tools>
    </gate>
    
    <gate name="coverage_completeness">
      <validation>Analysis covers all requested scope areas</validation>
      <threshold>scope_coverage >= 98%</threshold>
      <tools>Scope validator, Coverage analyzer</tools>
    </gate>
    
    <gate name="consistency_validation">
      <validation>Findings consistent across agent perspectives</validation>
      <threshold>consistency_score >= 90%</threshold>
      <tools>Consensus validator, Conflict resolver</tools>
    </gate>
  </analysis_quality_gates>
  
  <creative_cortex_gates>
    <gate name="timeline_accuracy">
      <validation>Code Health Timeline predictions calibrated</validation>
      <threshold>prediction_confidence >= 80%</threshold>
      <tools>Timeline validator, Historical comparison</tools>
    </gate>
    
    <gate name="pattern_detection">
      <validation>Bug DNA patterns properly identified</validation>
      <threshold>pattern_confidence >= 85%</threshold>
      <tools>Pattern analyzer, Cross-repository validation</tools>
    </gate>
    
    <gate name="risk_scoring">
      <validation>Risk scores properly calibrated and prioritized</validation>
      <threshold>risk_accuracy >= 90%</threshold>
      <tools>Risk validator, Priority analyzer</tools>
    </gate>
  </creative_cortex_gates>
</quality_assurance>
</roman_instruction>