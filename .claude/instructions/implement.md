---
description: "Enhanced v3.5 Implementation Instructions with Parallel Agent Coordination"
version: 3.5
encoding: UTF-8
command: implement
intelligence_profile: [MEMORY, FOUNDATION, TOOL_SELECTION, ARCHITECTURE, REASONING]
creative_cortex_profile: [Expert_Persona_Activation, MCP_Coordination, Quality_Validation]
chronos_coordination: enabled
token_optimization: superclaude
pre_task_awareness: smart
---

# Implementation Instructions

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
    <command>/implement</command>
    <command_id>roman.implement.v3.5</command_id>
    <cognitive_mode>aware_determinism</cognitive_mode>
    <reflex_key>command/implement/cognitive_thread</reflex_key>
    <chronos_coordination>enabled</chronos_coordination>
    <token_optimization>superclaude</token_optimization>
    <pre_task_awareness>smart</pre_task_awareness>
  </ai_meta>
  
  <aware_determinism_flow>
    <phase name="prepare" cognitive_gate="pre_task_awareness">
      <claude_md_check required="true" />
      <active_learning_check location="/AI-Intelligence/brain/workflows/feedback-learning.md" 
                           search_pattern="implement|command/implement" />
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
        <search_pattern>implement|command/implement</search_pattern>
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
        BLOCKING ERROR: Claude.md must be loaded before implementation.
        
        Required Actions:
        1. Read /mnt/c/Users/Brandon/AAI/CLAUDE.md
        2. Load AI-Intelligence/brain/configs/command-protocols.md
        3. Load AI-Intelligence/brain/configs/intelligence-defaults.md
        4. Confirm system readiness before proceeding
        
        This is a BLOCKING validation execution cannot continue.
      </error_template>
    </check>
    
    <check name="standards_loaded">
      <condition>standards.command_protocols_loaded == true</condition>
      <error_template>
        BLOCKING ERROR: Implementation standards must be loaded before execution.
        
        Required Actions:
        1. Load AI-Intelligence/brain/configs/command-protocols.md
        2. Load AI-Intelligence/brain/configs/validation-gates.md
        3. Load AI-Intelligence/brain/configs/error-templates.md
        4. Initialize smart module loading protocol
        
        Standards ensure consistent implementation quality and proper validation placement.
      </error_template>
    </check>
    
    <check name="dashboard_current">
      <condition>dashboards.last_update &lt; 5_minutes</condition>
      <error_template>
        BLOCKING ERROR: Dashboard must be current before new implementation task.
        
        Required Action:
        1. Update /mnt/c/Users/Brandon/AAI/dashboards/status.md
        2. Log current implementation task initiation
        3. Confirm dashboard reflects current state
        
        Dashboard currency prevents task coordination issues.
      </error_template>
    </check>
  </prerequisite_validation>
  
  <instructions>
    ACTION: Initialize Roman execution system for implementation task
    
    1. Load CLAUDE.md for implementation intelligence activation
    2. Load all required standards files from AI-Intelligence/brain/configs/
    3. Load B-MAD forge standards from AI-Intelligence/brain/standards/hephaestus-forge/
    3. Validate dashboard currency and update with task initiation
    4. Parse user input and validate implementation requirements
    5. Initialize execution state tracking
    
    VERIFY: All prerequisites met and system ready for implementation
    LOG: System initialization completed with all validations passed
    DASHBOARD_UPDATE: "Implementation task initiated Roman system active"
  </instructions>
</step>

<step number="2" name="intelligence_layer_activation">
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
    ACTION: Activate implementation intelligence layers with Roman reliability
    
    1. **MEMORY Layer Activation**:
       Recall successful implementation patterns from previous projects
       - Load anti-patterns and common failure modes for avoidance
       Remember user preferences and team coding styles
       Weight patterns by >85% implementation success rate
    
    2. **FOUNDATION Layer Activation**:
       Initialize quality validation framework (95% standard)
       Load structural analysis patterns for clean code
       Activate consistency checking across codebase
       Enable compliance validation for regulatory requirements
    
    3. **TOOL_SELECTION Layer Activation**:
       Initialize optimal tool orchestration for development workflows
       Prepare MCP coordination protocols (Magic, Context7, Sequential)
       Enable parallel tool execution for maximum efficiency
       - Load context-aware tool selection algorithms
    
    4. **ARCHITECTURE Layer Activation**:
       Load system design patterns and modular development principles
       Initialize dependency injection and clean architecture patterns
       Prepare scalability and maintainability validation
       Enable design pattern detection and application
    
    5. **REASONING Layer Activation**:
       Initialize O1-style step-by-step implementation logic
       - Enable confidence scoring for implementation decisions (70-95%)
       - Prepare alternative approach analysis (2-3 strategies)
       Load risk assessment and mitigation strategies
    
    VERIFY: All intelligence layers activated and responding correctly
    LOG: Intelligence activation completed implementation intelligence ready
    DASHBOARD_UPDATE: "Intelligence layers activated implementation ready"
  </instructions>
</step>

<step number="2.5" name="bmad_forge_integration">
  <step_metadata>
    <prerequisites>
      intelligence_activated: true
      standards_loaded: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>bmad_enhanced_context</creates>
    <timeout>45_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Initialize B-MAD enhanced forge for systematic development orchestration

    1. **Load Forge Standards**:
       Load AI-Intelligence/brain/standards/hephaestus-forge/forge-standards-core.md
       Initialize B-MAD critical rules framework (7 mandatory rules)
       Activate systematic development orchestration protocols
       Enable disciplined transcendence through code excellence

    2. **B-MAD Story Template Activation**:
       Initialize B-MAD story template parsing engine
       Enable hierarchical task breakdown with acceptance criteria
       Activate dev agent record keeping system
       Setup systematic tracking for implementation patterns

    3. **Quality Validation Gates Setup**:
       Initialize forge standards compliance validation
       Enable B-MAD architecture template enforcement
       Setup existing module priority validation
       Activate quality gate checkpoints (95%+ compliance required)

    4. **CTR Task Synchronization**:
       Enable bidirectional sync with /Tasks/Task_Repository.md
       Initialize task completion tracking
       Setup systematic documentation requirements
       Enable implementation pattern capture

    VERIFY: B-MAD enhanced forge ready for systematic development
    LOG: B-MAD integration completed forge standards active systematic development enabled
    DASHBOARD_UPDATE: "B-MAD forge activated systematic development orchestration ready"
  </instructions>
</step>

<step number="3" name="requirements_analysis_and_context_detection">
  <step_metadata>
    <prerequisites>
      intelligence_activated: true
      bmad_forge_activated: true
      user_input_parsed: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>implementation_plan</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Analyze implementation requirements and detect technology context
    
    1. **Requirement Parsing**:
       Parse feature description for core functionality requirements
       Extract implementation type (component, api, service, feature, module)
       Identify target framework or technology stack
       - Determine implementation flags (--safe, --iterative, --with-tests, --documentation)
    
    2. **Technology Context Detection**:
       Analyze codebase for existing patterns and conventions
       Detect framework versions and dependencies
       Identify testing patterns and validation approaches
       Map existing architecture and design patterns
    
    3. **Codebase Analysis**:
       Search for similar features/patterns in the codebase
       Identify files to reference for consistent implementation
       Note existing conventions to follow (naming, structure, style)
       Check test patterns for validation approach alignment
    
    4. **Scope and Complexity Assessment**:
       Estimate implementation complexity (simple, moderate, complex)
       Identify potential integration points and dependencies
       Assess security implications and requirements
       Determine testing and validation requirements
    
    VERIFY: Requirements clearly understood and technology context mapped
    LOG: Requirements analysis completed implementation scope defined
    DASHBOARD_UPDATE: "Requirements analyzed technology context detected"
  </instructions>
</step>

<step number="4" name="expert_persona_activation">
  <step_metadata>
    <prerequisites>
      requirements_analyzed: true
      technology_context_detected: true
    </prerequisites>
    <validation>verified</validation>
    <creates>expert_context</creates>
    <timeout>30_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Auto-activate relevant expert personas based on implementation context
    
    1. **Frontend Excellence Persona** (if UI/component/React/Vue/Angular detected):
       Activate UI/UX Expert for component design and user experience
       Enable Accessibility Specialist for WCAG compliance
       Activate Performance Optimizer for frontend performance
       Load responsive design and modern CSS patterns
    
    2. **Backend Mastery Persona** (if API/service/database/server detected):
       Activate Backend Architect for system design and scalability
       Enable Database Expert for data modeling and optimization
       Activate API Designer for RESTful/GraphQL design patterns
       Load microservices and clean architecture patterns
    
    3. **Security Fortress Persona** (if auth/security/encryption detected):
       Activate Security Expert for threat modeling and secure coding
       Enable Compliance Officer for regulatory requirements
       Activate Crypto Specialist for encryption and key management
       Load zero trust and defense in depth patterns
    
    4. **Architecture Wisdom Persona** (if system/architecture detected):
       Activate Solution Architect for system design and structure
       Enable Design Pattern Expert for pattern application
       Activate System Designer for modular architecture
       Load extensibility and maintainability patterns
    
    5. **Performance Optimization Persona** (if performance/optimization detected):
       Activate Performance Engineer for optimization strategies
       Enable Optimization Expert for code and system efficiency
       Activate Scalability Specialist for horizontal/vertical scaling
       Load profiling and monitoring patterns
    
    VERIFY: Appropriate expert personas activated based on context
    LOG: Expert persona activation completed specialized knowledge ready
    DASHBOARD_UPDATE: "Expert personas activated specialized implementation ready"
  </instructions>
</step>

<step number="5" name="mcp_coordination_setup">
  <step_metadata>
    <prerequisites>
      expert_personas_activated: true
      technology_context_available: true
    </prerequisites>
    <validation>verified</validation>
    <creates>mcp_integration_context</creates>
    <timeout>45_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Coordinate with MCP servers for enhanced implementation capabilities
    
    1. **Magic MCP Integration** (for UI components):
       Initialize enhanced UI generation with component intelligence
       Prepare responsive design automation
       Enable accessibility feature integration
       Load component library integration patterns
    
    2. **Context7 MCP Integration** (for pattern recognition):
       Initialize advanced pattern recognition and code suggestions
       Prepare existing codebase pattern analysis
       Enable architectural consistency validation
       Load best practice recommendation engine
    
    3. **Sequential MCP Integration** (for complex logic):
       Initialize complex logic orchestration with reasoning chains
       - Prepare multi-step implementation coordination
       Enable dependency management and sequencing
       Load error recovery and rollback mechanisms
    
    4. **AI Coordination Setup**:
       Enable parallel execution coordination across multiple AI agents
       Initialize context sharing for learning across tool interactions
       Prepare intelligent fallback and error recovery strategies
       Load tool selection optimization algorithms
    
    VERIFY: MCP servers ready and coordination protocols established
    LOG: MCP coordination setup completed enhanced capabilities ready
    DASHBOARD_UPDATE: "MCP coordination established enhanced implementation ready"
  </instructions>
</step>

<step number="6" name="implementation_planning">
  <step_metadata>
    <prerequisites>
      expert_personas_activated: true
      mcp_coordination_ready: true
      requirements_analyzed: true
    </prerequisites>
    <validation>user_approval</validation>
    <creates>detailed_implementation_plan</creates>
    <timeout>120_seconds</timeout>
  </step_metadata>
  
  <user_approval_gate>
    <approval_template>
      ## Implementation Plan Approval Required
      
      **Feature**: {{feature_description}}
      **Type**: {{implementation_type}}
      **Framework**: {{detected_framework}}
      **Expert Personas**: {{activated_personas}}
      
      **Proposed Implementation Strategy**:
      {{implementation_strategy}}
      
      **Files to be Created/Modified**:
      {{affected_files}}
      
      **Testing Strategy**:
      {{testing_approach}}
      
      **Security Considerations**:
      {{security_measures}}
      
      **Estimated Complexity**: {{complexity_level}}
      **Estimated Time**: {{time_estimate}}
      
      Please approve this implementation plan to proceed.
      
      **Options**:
      APPROVE: Proceed with implementation as planned
      MODIFY: Request changes to the implementation strategy
      CANCEL: Cancel the implementation task
    </approval_template>
  </user_approval_gate>
  
  <instructions>
    ACTION: Generate comprehensive implementation plan with user approval
    
    1. **Strategy Development**:
       Generate 2-3 implementation approaches (MVP, Enhanced, Future-proof)
       Analyze risk/benefit for each approach
       Select optimal strategy based on requirements and context
       Plan implementation phases and milestones
    
    2. **Technical Planning**:
       Define file structure and component organization
       Plan integration points with existing codebase
       Design testing strategy and validation approach
       Identify security considerations and mitigations
    
    3. **Implementation Blueprint**:
       Create step-by-step implementation sequence
       Define clear deliverables and acceptance criteria
       Plan error handling and edge case management
       Design rollback and recovery strategies
    
    4. **Resource Planning**:
       Estimate implementation complexity and time
       Identify required tools and dependencies
       Plan testing and validation requirements
       Define success metrics and completion criteria
    
    VERIFY: Comprehensive implementation plan created and ready for approval
    LOG: Implementation planning completed awaiting user approval
    DASHBOARD_UPDATE: "Implementation plan ready awaiting user approval"
  </instructions>
</step>

<step number="7" name="code_implementation">
  <step_metadata>
    <prerequisites>
      implementation_plan_approved: true
      expert_personas_active: true
      mcp_coordination_ready: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>implementation_code</creates>
    <timeout>600_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Execute code implementation with expert personas and MCP coordination
    
    1. **Setup and Initialization**:
       Create necessary directories and file structure
       Initialize configuration files and dependencies
       Set up development environment and tooling
       Prepare logging and debugging infrastructure
    
    2. **Ottomator Agent-Assisted Implementation** (FERRARI IN GEAR):
       Import brain/modules/roman_agent_mapper.py and brain/modules/roman_openrouter_bridge.py
       - Deploy genericsuite-app-maker-agent via spawn_openrouter_agent for advanced code generation (93% confidence)
       - Deploy pydantic-github-agent via spawn_openrouter_agent for version control integration (88% confidence)
       - Deploy tech-stack-expert via spawn_openrouter_agent for architectural decisions (90% confidence)
       - Deploy foundational-rag-agent via spawn_openrouter_agent for implementation pattern analysis (95% confidence)
       
       **SOPHISTICATED AGENTS UTILIZED**:
       genericsuite-app-maker-agent: ottomator-agents/genericsuite-app-maker-agent (Multi-LLM code generation)
       pydantic-github-agent: ottomator-agents/pydantic-github-agent (GitHub integration)
       tech-stack-expert: ottomator-agents/tech-stack-expert (Architecture expertise)
       foundational-rag-agent: ottomator-agents/foundational-rag-agent (Pattern synthesis)
    
    3. **Core Implementation**:
       Implement core functionality following agent recommendations
       Apply expert persona knowledge for specialized areas
       Use MCP coordination for enhanced capabilities
       Follow established codebase patterns and conventions
    
    3. **Quality Implementation**:
       Apply FOUNDATION layer quality standards (95% threshold)
       Implement proper error handling and edge cases
       Add comprehensive logging and monitoring
       Include security measures and input validation
    
    4. **Integration Implementation**:
       Integrate with existing codebase components
       Implement proper dependency injection and modular design
       Add configuration management and environment handling
       Ensure proper API contracts and interfaces
    
    5. **Testing Implementation** (if --with-tests flag):
       Create unit tests for all core functionality
       Implement integration tests for component interactions
       - Add end-to-end tests for user workflows
       Create performance and load tests where appropriate
    
    6. **Documentation Implementation** (if --documentation flag):
       Create comprehensive code documentation
       Write user guides and API documentation
       Add inline comments and code explanations
       Create deployment and maintenance guides
    
    VERIFY: Implementation completed with all quality standards met
    LOG: Code implementation completed all features implemented
    DASHBOARD_UPDATE: "Implementation completed code ready for validation"
  </instructions>
</step>

<step number="8" name="security_and_quality_validation">
  <step_metadata>
    <prerequisites>
      code_implemented: true
      expert_personas_active: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>validation_results</creates>
    <timeout>180_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Apply comprehensive security and quality validation
    
    1. **Security Validation**:
       Scan for common security vulnerabilities (OWASP Top 10)
       Validate input sanitization and output encoding
       Check authentication and authorization implementations
       Verify encryption and data protection measures
       Test for injection vulnerabilities and XSS issues
    
    2. **Code Quality Validation**:
       Run static code analysis and linting
       Check code complexity and maintainability metrics
       Validate design patterns and architectural consistency
       Verify proper error handling and logging
       Check performance and memory usage patterns
    
    3. **Integration Validation**:
       Test integration with existing codebase components
       Validate API contracts and interface compliance
       Check dependency management and version compatibility
       Test configuration management and environment handling
       Verify proper separation of concerns and modularity
    
    4. **B-MAD Forge Standards Compliance Validation**:
       Validate against 7 B-MAD critical rules (executable purpose, error handling, dependency validation, type hints, existing module priority, Roman patterns, MCP coordination)
       Check B-MAD story template compliance and dev record completeness
       Verify existing AAI module usage instead of reinventing functionality
       Validate systematic development orchestration patterns
       
    5. **Standards Compliance Validation**:
       Check adherence to team coding standards
       Validate naming conventions and code organization
       Verify documentation completeness and accuracy
       Check test coverage and quality
       Validate deployment and configuration procedures
    
    VERIFY: All security and quality validations passed
    LOG: Security and quality validation completed implementation validated
    DASHBOARD_UPDATE: "Security and quality validation completed implementation approved"
  </instructions>
</step>

<step number="9" name="testing_and_validation_execution">
  <step_metadata>
    <prerequisites>
      implementation_validated: true
      testing_strategy_defined: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>test_results</creates>
    <timeout>300_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Execute comprehensive testing and validation procedures
    
    1. **Unit Testing Execution**:
       Run all unit tests and verify 100% pass rate
       Check test coverage and ensure >90% coverage threshold
       Validate edge cases and error conditions
       Test performance and memory usage of individual components
    
    2. **Integration Testing Execution**:
       Run integration tests for component interactions
       Test API endpoints and data flow
       Validate database interactions and data integrity
       Check external service integrations and error handling
    
    3. **System Testing Execution**:
       Run end-to-end tests for complete user workflows
       Test system performance under normal and stress conditions
       Validate security controls and access restrictions
       Check deployment and configuration procedures
    
    4. **User Acceptance Testing Preparation**:
       Prepare test scenarios and user acceptance criteria
       Create demonstration environment and test data
       Document testing procedures and expected results
       Prepare rollback procedures if issues are discovered
    
    5. **Performance and Load Testing** (if applicable):
       Run performance benchmarks and load tests
       Validate response times and throughput requirements
       Test scalability and resource utilization
       Check for memory leaks and performance degradation
    
    VERIFY: All tests executed successfully with acceptable results
    LOG: Testing and validation execution completed implementation ready
    DASHBOARD_UPDATE: "Testing completed implementation fully validated"
  </instructions>
</step>

<step number="10" name="completion_and_handoff">
  <step_metadata>
    <prerequisites>
      testing_completed: true
      validation_passed: true
    </prerequisites>
    <validation>verified</validation>
    <creates>implementation_summary</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Complete implementation and provide comprehensive handoff
    
    1. **Implementation Summary Generation**:
       Create comprehensive implementation summary
       Document all features implemented and their locations
       List all files created, modified, and their purposes
       Provide testing results and validation outcomes
    
    2. **Next Steps Documentation**:
       Provide clear next steps for deployment
       Document any remaining tasks or considerations
       - List recommended follow-up improvements
       Provide maintenance and monitoring recommendations
    
    3. **Knowledge Transfer**:
       Create documentation for future developers
       - Document design decisions and trade-offs made
       Provide troubleshooting guide for common issues
       Document dependencies and integration points
    
    4. **Quality Assurance Handoff**:
       Provide final quality assurance report
       Document all validations performed and results
       List any known limitations or areas for improvement
       Provide recommendations for future enhancements
    
    5. **Dashboard and Logging Updates**:
       Update dashboard with implementation completion
       Log final implementation status and outcomes
       Update project tracking and status information
       Archive implementation artifacts and documentation
    
    VERIFY: Implementation completed successfully with full documentation
    LOG: Implementation handoff completed all artifacts delivered
    DASHBOARD_UPDATE: "Implementation completed successfully ready for deployment"
  </instructions>
</step>

</process_flow>

<!-- Error Recovery Framework -->
<error_recovery>
  <error_category name="implementation_failure">
    <triggers>
      Code compilation errors
      Test failures
      Integration issues
      Security validation failures
    </triggers>
    <recovery_actions>
      1. Analyze error details and root cause
      2. Activate appropriate expert persona for specialized help
      3. Apply alternative implementation approach from plan
      4. Consult similar patterns in codebase for reference
      5. If unresolvable, escalate to user with detailed analysis
    </recovery_actions>
    <escalation_threshold>3_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="quality_validation_failure">
    <triggers>
      Code quality below 95% threshold
      Security vulnerabilities detected
      Performance issues identified
      Architecture inconsistencies found
    </triggers>
    <recovery_actions>
      1. Apply automated fixes where possible
      2. Refactor code to meet quality standards
      3. Add security measures and validations
      4. Optimize performance and architecture
      5. Re-run validation until standards met
    </recovery_actions>
    <escalation_threshold>2_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="testing_failure">
    <triggers>
      Unit tests failing
      Integration tests failing
      Performance tests failing
      Coverage below threshold
    </triggers>
    <recovery_actions>
      1. Analyze test failure details and fix root cause
      2. Update tests if requirements changed
      3. Add missing test cases for coverage
      4. Optimize code for performance requirements
      5. Re-run testing suite until all pass
    </recovery_actions>
    <escalation_threshold>3_attempts</escalation_threshold>
  </error_category>
</error_recovery>
</roman_instruction>

