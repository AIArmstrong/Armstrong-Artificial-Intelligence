---
description: "Testing Instructions for AAI Roman System Supreme Testing Orchestrator"
version: 1.0
encoding: UTF-8
command: test
intelligence_profile: [MEMORY, FOUNDATION, REASONING, RESEARCH, ORCHESTRATION]
creative_cortex_profile: [Flaky_Test_Predictor, User_Flow_Aware_Coverage, Evolutionary_Test_Generation, Predictive_Quality_Assurance, Test_Intelligence_Analytics]
---

# Testing Instructions

<roman_instruction>
<ai_meta>
  <parsing_rules>
    Process XML blocks first for structured data
    Execute instructions in sequential order
    Load Claude.md before ANY execution
    Update dashboard after EVERY step
    Use blocking validations for critical checkpoints
    Deploy intelligent testing orchestration with debug and supreme modes
  </parsing_rules>
  <aai_intelligence>
    MEMORY: Learn from test patterns and failure modes across projects
    FOUNDATION: Ensure comprehensive baseline test coverage (90%+ target)
    REASONING: Generate test cases based on code complexity analysis
    RESEARCH: Research latest testing frameworks and best practices
    ORCHESTRATION: Coordinate testing across multiple environments and agents
  </aai_intelligence>
  <creative_cortex>
    Flaky_Test_Predictor: ML-powered nondeterminism detection with stability scoring
    User_Flow_Aware_Coverage: Real user analytics integration for test prioritization
    Evolutionary_Test_Generation: AI-powered test case evolution based on bug patterns
    Predictive_Quality_Assurance: Pre-deployment confidence scoring with rollback readiness
    Test_Intelligence_Analytics: Effectiveness analysis with cross-component impact
  </creative_cortex>
  <standards_integration>
    Load brain/standards/command-protocols.md for execution rules
    - Apply brain/standards/validation-gates.md for checkpoint definitions
    - Reference brain/standards/error-templates.md for consistent messaging
    - Follow brain/standards/intelligence-defaults.md for smart module loading
  </standards_integration>
</ai_meta>

<process_flow>

<step number="1" name="system_initialization">
  <step_metadata>
    <prerequisites>
      <claude_md_loaded>true</claude_md_loaded>
      <standards_loaded>true</standards_loaded>
      <dashboard_current>true</dashboard_current>
      <test_target_validated>true</test_target_validated>
    </prerequisites>
    <validation>blocking</validation>
    <creates>system_context</creates>
    <timeout>30_seconds</timeout>
  </step_metadata>
  
  <prerequisite_validation>
    <check name="claude_md_loaded">
      <condition>memory.claude_md_content != null</condition>
      <error_template>
        BLOCKING ERROR: Claude.md must be loaded before testing execution.
        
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
        BLOCKING ERROR: Testing standards must be loaded before execution.
        
        Required Actions:
        1. Load brain/standards/command-protocols.md
        2. Load brain/standards/validation-gates.md
        3. Load brain/standards/error-templates.md
        4. Initialize smart module loading protocol
        
        Standards ensure consistent testing quality and proper validation placement.
      </error_template>
    </check>
    
    <check name="dashboard_current">
      <condition>dashboards.last_update &lt; 5_minutes</condition>
      <error_template>
        BLOCKING ERROR: Dashboard must be current before new testing task.
        
        Required Action:
        1. Update /mnt/c/Users/Brandon/AAI/dashboards/status.md
        2. Log current testing task initiation
        3. Confirm dashboard reflects current state
        
        Dashboard currency prevents task coordination issues.
      </error_template>
    </check>
    
    <check name="test_target_validated">
      <condition>test_target != null &amp;&amp; target_accessible == true</condition>
      <error_template>
        BLOCKING ERROR: Test target must be specified and accessible.
        
        Required Actions:
        1. Validate test target exists and is accessible
        2. Check permissions for target files/directories
        3. Confirm test configuration is available
        4. Initialize test context and metadata
        
        Testing requires valid and accessible target.
      </error_template>
    </check>
  </prerequisite_validation>
  
  <instructions>
    ACTION: Initialize Roman execution system for testing task
    
    1. Load Claude.md for testing intelligence activation
    2. Load all required standards files from brain/standards/
    3. Validate dashboard currency and update with task initiation
    4. Parse test target and validate accessibility
    5. Initialize execution state tracking for testing
    
    VERIFY: All prerequisites met and system ready for testing
    LOG: System initialization completed with all validations passed
    DASHBOARD_UPDATE: "Testing task initiated Roman system active for {{test_target}}"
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
    ACTION: Activate testing intelligence layers with Roman reliability
    
    1. **MEMORY Layer Activation**:
       Learn from test patterns and failure modes across projects
       Remember and predict flaky test behaviors and nondeterminism
       Recall effective coverage strategies and testing patterns
       Remember testing best practices for specific frameworks and technologies
    
    2. **FOUNDATION Layer Activation**:
       Ensure comprehensive baseline test coverage (90%+ target)
       Enforce testing quality standards and best practices
       Validate consistency across test suites and patterns
       Check against testing compliance and regulatory requirements
    
    3. **REASONING Layer Activation**:
       Generate intelligent test cases based on code complexity analysis
       - Analyze test failures with step-by-step reasoning chains
       Reason about optimal test coverage strategies and priorities
       Assess testing risks and prioritize critical test paths
    
    4. **RESEARCH Layer Activation**:
       Research latest testing frameworks and best practices
       Research security testing patterns and vulnerability methodologies
       Research performance testing standards and benchmarking tools
       Stay current with testing industry standards and compliance requirements
    
    5. **ORCHESTRATION Layer Activation**:
       Coordinate testing across multiple environments and platforms
       Orchestrate parallel test execution for maximum efficiency
       Coordinate multiple testing agents and specialists
       Optimize testing workflows for maximum effectiveness and reliability
    
    VERIFY: All intelligence layers activated and responding correctly
    LOG: Intelligence activation completed testing intelligence ready
    DASHBOARD_UPDATE: "Intelligence layers activated comprehensive testing ready"
  </instructions>
</step>

<step number="3" name="test_discovery_and_categorization">
  <step_metadata>
    <prerequisites>
      intelligence_activated: true
      test_target_validated: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>test_inventory</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Discover and categorize available tests with intelligent analysis
    
    1. **Test Discovery**:
       Scan target directories for test files and test suites
       Identify test frameworks in use (jest, pytest, cargo test, etc.)
       Discover test configuration files and setup scripts
       Map test dependencies and infrastructure requirements
    
    2. **Test Categorization**:
       Categorize tests by type: unit, integration, e2e, performance, security
       Group tests by component, module, and system boundaries
       - Identify critical test paths and business-impact priorities
       Classify tests by stability and flakiness risk assessment
    
    3. **Coverage Analysis Preparation**:
       Analyze existing test coverage patterns and gaps
       Identify untested code paths and missing scenarios
       Map test coverage to user flows and business functionality
       Assess coverage effectiveness and maintenance burden
    
    4. **Test Quality Assessment**:
       Evaluate test code quality and maintainability
       Identify flaky tests and nondeterministic behaviors
       Assess test execution performance and optimization opportunities
       Analyze test dependencies and isolation requirements
    
    VERIFY: Complete test inventory created with categorization and quality assessment
    LOG: Test discovery completed comprehensive test inventory ready
    DASHBOARD_UPDATE: "Test discovery completed - {{test_count}} tests categorized"
  </instructions>
</step>

<step number="4" name="creative_cortex_activation">
  <step_metadata>
    <prerequisites>
      test_inventory_created: true
      intelligence_layers_active: true
    </prerequisites>
    <validation>verified</validation>
    <creates>creative_cortex_context</creates>
    <timeout>30_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Activate creative cortex innovations for supreme testing capability
    
    1. **Flaky Test Predictor Activation**:
       Initialize ML-powered algorithms for nondeterministic test behavior detection
       Prepare isolation strategies for flaky test identification and mitigation
       Enable stability scoring and reliability tracking over time
       Load CI/CD pipeline optimization patterns for maximum stability
    
    2. **User Flow Aware Coverage Activation**:
       Initialize real user analytics integration for test prioritization
       Prepare critical user flow mapping to comprehensive test coverage
       Enable usage pattern analysis for test priority optimization
       Load business impact weighting for test coverage decisions
    
    3. **Evolutionary Test Generation Activation**:
       Initialize AI-powered test case generation based on historical bug patterns
       Prepare evolutionary improvement algorithms for test case evolution
       - Enable behavior-driven test generation from requirements and specifications
       Load adaptive coverage algorithms based on code changes and risk assessment
    
    4. **Predictive Quality Assurance Activation**:
       Initialize deployment confidence scoring based on test results and coverage
       Prepare automatic optimal testing environment provisioning
       Enable risk prediction algorithms for deployment risk assessment
       Load rollback readiness assessment and failure recovery capabilities
    
    5. **Test Intelligence Analytics Activation**:
       Initialize test effectiveness analysis and maintenance burden assessment
       - Prepare cross-component impact analysis for change assessment
       Enable optimization recommendation generation for test suite improvement
       Load ROI analysis for different testing strategies and approaches
    
    VERIFY: All creative cortex innovations activated and ready
    LOG: Creative cortex activation completed supreme testing capabilities ready
    DASHBOARD_UPDATE: "Creative cortex activated supreme testing innovations ready"
  </instructions>
</step>

<step number="5" name="testing_mode_selection_and_configuration">
  <step_metadata>
    <prerequisites>
      creative_cortex_active: true
      test_inventory_available: true
    </prerequisites>
    <validation>user_approval</validation>
    <creates>testing_configuration</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <user_approval_gate>
    <approval_template>
      ## Testing Configuration Approval Required
      
      **Test Target**: {{test_target}}
      **Test Type**: {{test_type}}
      **Testing Mode**: {{testing_mode}}
      **Coverage Target**: {{coverage_target}}
      
      **Discovered Tests**:
      Unit Tests: {{unit_test_count}}
      Integration Tests: {{integration_test_count}}
      E2E Tests: {{e2e_test_count}}
      Performance Tests: {{performance_test_count}}
      Security Tests: {{security_test_count}}
      
      **Testing Strategy**:
      {{testing_strategy}}
      
      **Creative Cortex Features**:
      {{cortex_features}}
      
      **Estimated Execution Time**: {{execution_time_estimate}}
      **Coverage Improvement**: {{coverage_improvement_estimate}}
      
      Please approve this testing configuration to proceed.
      
      **Options**:
      APPROVE: Proceed with testing as configured
      MODIFY: Request changes to the testing strategy
      CANCEL: Cancel the testing task
    </approval_template>
  </user_approval_gate>
  
  <instructions>
    ACTION: Configure testing mode and strategy with user approval
    
    1. **Mode Selection**:
       - **Standard Mode**: Basic test execution with reporting
       - **Debug Mode**: Comprehensive bug analysis, reproduction, and fix workflow
       - **Orchestrated Mode**: Multi-agent development workflow with research-driven approach
       - **Supreme Mode**: All intelligence layers and creative cortex features active
       - **Predictive Mode**: Evolutionary testing with predictive analysis
    
    2. **Testing Strategy Configuration**:
       Configure test execution order and dependencies
       Set up parallel execution and orchestration parameters
       Configure coverage thresholds and quality gates
       Set up environment provisioning and configuration management
    
    3. **Creative Cortex Configuration**:
       Configure flaky test prediction and mitigation strategies
       Set up user flow integration and business impact weighting
       Configure evolutionary test generation parameters
       Set up predictive QA and deployment confidence scoring
       Configure test intelligence analytics and optimization
    
    4. **Quality and Performance Configuration**:
       Set coverage targets and quality thresholds
       Configure performance benchmarks and optimization targets
       - Set up monitoring and real-time analysis parameters
       Configure retry logic and error recovery mechanisms
    
    VERIFY: Testing configuration complete and approved by user
    LOG: Testing configuration completed strategy approved and ready
    DASHBOARD_UPDATE: "Testing configuration approved - {{testing_mode}} mode ready"
  </instructions>
</step>

<step number="6" name="test_execution_orchestration">
  <step_metadata>
    <prerequisites>
      testing_configuration_approved: true
      creative_cortex_active: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>test_execution_results</creates>
    <timeout>1800_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Execute comprehensive testing with intelligent orchestration
    
    1. **Standard Testing Execution** (if standard mode):
       Discover and categorize available tests with intelligent classification
       Execute tests with appropriate configuration and environment setup
       Monitor test results and collect comprehensive metrics
       Generate structured test reports with improvement recommendations
       Provide actionable insights for test optimization and enhancement
    
    2. **Debug Mode Execution** (if debug mode selected):
       Perform comprehensive bug analysis from multiple sources (issues, error text, screenshots, logs)
       Execute automated test failure reproduction and detailed analysis
       Conduct root cause identification with comprehensive debugging information
       Implement fixes with verification and regression testing procedures
       Complete bug resolution workflow with comprehensive documentation
    
    3. **Orchestrated Mode Execution** (if orchestrated mode selected):
       Deploy three specialized agents: Orchestrator, Developer, and Reviewer
       Execute research-driven test development with MCP tools integration
       - Generate template-based tests for consistency and quality assurance
       - Run multi-cycle development-review workflow with strict quality enforcement
       - Perform evidence-based test validation with external verification
    
    4. **Supreme Mode Execution** (if supreme mode selected):
       Activate all intelligence layers with creative cortex innovations
       Execute predictive testing with evolutionary test generation
       - Apply flaky test prediction and real-time mitigation strategies
       - Integrate user flow analytics for business-critical test prioritization
       Generate deployment confidence scores with comprehensive risk assessment
    
    5. **Real-Time Monitoring and Optimization**:
       Monitor test execution progress with intelligent failure detection
       Apply flaky test prediction and automatic retry strategies
       Optimize test execution order based on dependency analysis
       - Provide real-time feedback and progress updates
       Handle test failures with intelligent debugging and recovery
    
    VERIFY: Test execution completed with comprehensive results and analysis
    LOG: Test execution orchestration completed comprehensive results ready
    DASHBOARD_UPDATE: "Test execution completed - {{passed_tests}}/{{total_tests}} passed"
  </instructions>
</step>

<step number="7" name="creative_cortex_analysis_and_enhancement">
  <step_metadata>
    <prerequisites>
      test_execution_completed: true
      creative_cortex_active: true
    </prerequisites>
    <validation>verified</validation>
    <creates>enhanced_test_analysis</creates>
    <timeout>180_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Apply creative cortex innovations for enhanced test analysis
    
    0. **Ottomator Testing Agent Deployment** (FERRARI IN GEAR):
       Import brain/modules/roman_agent_mapper.py and brain/modules/roman_openrouter_bridge.py
       - Deploy r1-distill-rag via spawn_openrouter_agent for advanced quality assessment (91% confidence)
       - Deploy n8n-github-assistant via spawn_openrouter_agent for CI/CD integration (85% confidence)
       - Deploy ottomarkdown-agent via spawn_openrouter_agent for documentation testing (87% confidence)
       - Deploy pydantic-github-agent via spawn_openrouter_agent for test automation (88% confidence)
       
       **TESTING AGENTS UTILIZED**:
       r1-distill-rag: ottomator-agents/r1-distill-rag (R1-style reasoning for quality)
       n8n-github-assistant: ottomator-agents/n8n-github-assistant (CI/CD automation)
       ottomarkdown-agent: ottomator-agents/ottomarkdown-agent (Document testing)
       pydantic-github-agent: ottomator-agents/pydantic-github-agent (Test automation)
    
    1. **Flaky Test Prediction Analysis** (Agent-Enhanced):
       Deploy agents to apply ML algorithms for nondeterministic test behavior detection
       Generate stability scores and reliability assessments through agent analysis
       Provide specific isolation strategies via agent recommendations
       - Optimize CI/CD pipelines using n8n-github-assistant expertise
    
    2. **User Flow Aware Coverage Analysis**:
       Integrate real user analytics data into test coverage analysis
       Map critical user flows to comprehensive test coverage requirements
       Prioritize test coverage based on actual user behavior patterns
       Weight test coverage decisions by business impact and user value
    
    3. **Evolutionary Test Generation**:
       Generate new test cases based on historical bug patterns and failures
       Evolve existing test cases based on failure analysis and code changes
       - Auto-create behavior-driven tests from requirements and specifications
       Adapt test generation algorithms based on code changes and risk patterns
    
    4. **Predictive Quality Assurance**:
       Generate deployment confidence scores based on comprehensive test results
       Automatically provision optimal testing environments for different scenarios
       Predict deployment risks based on test coverage and historical data
       Assess rollback readiness and failure recovery capabilities
    
    5. **Test Intelligence Analytics**:
       Analyze test effectiveness and maintenance burden across the test suite
       - Perform cross-component impact analysis for code changes
       Generate optimization recommendations for test suite improvement
       Analyze return on investment for different testing strategies
    
    VERIFY: Creative cortex analysis completed with actionable insights
    LOG: Creative cortex analysis completed enhanced insights generated
    DASHBOARD_UPDATE: "Creative cortex analysis completed predictive insights ready"
  </instructions>
</step>

<step number="8" name="comprehensive_reporting_and_recommendations">
  <step_metadata>
    <prerequisites>
      test_execution_completed: true
      creative_cortex_analysis_completed: true
    </prerequisites>
    <validation>blocking</validation>
    <creates>comprehensive_test_report</creates>
    <timeout>120_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Generate comprehensive test report with intelligent recommendations
    
    1. **Executive Summary Generation**:
       Create high-level test execution summary with key metrics
       Generate test reliability score and deployment confidence assessment
       Provide overall quality assessment and trend analysis
       Include predictive insights and risk assessments
    
    2. **Detailed Test Results**:
       Generate comprehensive test results with pass/fail status
       Include performance metrics and execution time analysis
       Provide coverage analysis with gap identification
       Document flaky test identification and mitigation strategies
    
    3. **Creative Cortex Insights**:
       Include flaky test prediction results with stability scores
       Provide user flow coverage analysis and business impact assessment
       Document evolutionary test generation recommendations
       Include predictive QA insights and deployment readiness
       Provide test intelligence analytics and optimization recommendations
    
    4. **Actionable Recommendations**:
       Generate specific recommendations for test improvement
       Provide optimization strategies for test execution and coverage
       Include suggestions for flaky test mitigation and stability improvement
       Recommend new test cases based on evolutionary generation
       Provide deployment confidence assessment and risk mitigation
    
    5. **Multi-Format Output Generation**:
       Generate text format for immediate review and consumption
       Create JSON format for programmatic integration and analysis
       Include dashboard format for executive overview and metrics
       Generate detailed format for comprehensive analysis and deep dive
    
    VERIFY: Comprehensive test report generated with all formats and recommendations
    LOG: Comprehensive reporting completed test report ready for delivery
    DASHBOARD_UPDATE: "Test report generated comprehensive analysis ready"
  </instructions>
</step>

<step number="9" name="test_optimization_and_evolution">
  <step_metadata>
    <prerequisites>
      comprehensive_report_generated: true
      creative_cortex_analysis_available: true
    </prerequisites>
    <validation>verified</validation>
    <creates>test_optimization_plan</creates>
    <timeout>120_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Generate test optimization plan and evolutionary improvements
    
    1. **Test Suite Optimization**:
       Identify redundant tests and consolidation opportunities
       Optimize test execution order for maximum efficiency
       Recommend parallel execution strategies and resource allocation
       Suggest test refactoring for improved maintainability
    
    2. **Coverage Optimization**:
       Identify coverage gaps and recommend new test cases
       Optimize test coverage based on user flow analytics
       Recommend coverage strategies for maximum business impact
       Suggest coverage measurement and monitoring improvements
    
    3. **Flaky Test Mitigation**:
       Provide specific mitigation strategies for identified flaky tests
       Recommend test isolation and stability improvements
       Suggest environment and configuration optimizations
       Provide monitoring and detection strategies for ongoing stability
    
    4. **Evolutionary Test Generation**:
       Generate new test cases based on bug pattern analysis
       Recommend test evolution strategies based on code changes
       - Suggest behavior-driven test development approaches
       Provide adaptive testing strategies for changing requirements
    
    5. **Performance and Scalability Optimization**:
       Recommend test execution performance improvements
       Suggest scalable testing strategies for large codebases
       Provide resource optimization recommendations
       Suggest monitoring and alerting improvements for test performance
    
    VERIFY: Test optimization plan generated with evolutionary improvements
    LOG: Test optimization completed evolutionary plan ready
    DASHBOARD_UPDATE: "Test optimization plan ready evolutionary improvements identified"
  </instructions>
</step>

<step number="10" name="completion_and_knowledge_preservation">
  <step_metadata>
    <prerequisites>
      comprehensive_report_ready: true
      optimization_plan_generated: true
    </prerequisites>
    <validation>verified</validation>
    <creates>testing_knowledge_base</creates>
    <timeout>60_seconds</timeout>
  </step_metadata>
  
  <instructions>
    ACTION: Complete testing and preserve knowledge for future improvements
    
    1. **Final Validation and Quality Check**:
       Validate all test results meet quality and reliability standards
       Check completeness of recommendations and optimization strategies
       Verify creative cortex insights are actionable and accurate
       Confirm test execution met or exceeded coverage and quality targets
    
    2. **Knowledge Preservation**:
       Update testing memory with successful patterns and strategies
       Store flaky test patterns and mitigation strategies for future reference
       Archive test intelligence analytics for comparative analysis
       Update user flow patterns and business impact assessments
    
    3. **Integration Preparation**:
       Prepare test results for integration with CI/CD pipelines
       Generate deployment confidence assessments for release decisions
       Create monitoring and alerting recommendations for ongoing quality
       Document rollback and recovery procedures based on test insights
    
    4. **Continuous Improvement Setup**:
       Set up continuous test monitoring and analysis
       Configure evolutionary test generation for ongoing improvements
       Enable predictive test failure detection and prevention
       Setup test intelligence analytics for ongoing optimization
    
    5. **Final Dashboard Update and Completion**:
       Update dashboard with final test results and confidence scores
       Log comprehensive testing metrics and success indicators
       Archive testing artifacts for future reference and comparison
       Provide clear next steps and deployment recommendations
    
    VERIFY: Testing completed successfully with knowledge preservation
    LOG: Testing completion successful all artifacts and knowledge preserved
    DASHBOARD_UPDATE: "Testing completed successfully - {{test_reliability}}% reliability achieved"
  </instructions>
</step>

</process_flow>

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
      1. Retry test execution with alternative configuration
      2. Rebuild test environment and dependencies
      3. Apply flaky test mitigation strategies
      4. Fall back to subset testing with critical tests only
      5. If unresolvable, escalate with detailed failure analysis
    </recovery_actions>
    <escalation_threshold>3_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="creative_cortex_failure">
    <triggers>
      Flaky test prediction failures
      User flow analytics unavailable
      Evolutionary generation errors
      Predictive analysis failures
    </triggers>
    <recovery_actions>
      1. Fall back to standard testing without creative cortex features
      2. Use simplified analysis algorithms
      3. Apply conservative prediction strategies
      4. Generate basic recommendations without advanced insights
      5. Document limitations and suggest manual review
    </recovery_actions>
    <escalation_threshold>2_attempts</escalation_threshold>
  </error_category>
  
  <error_category name="coverage_analysis_failure">
    <triggers>
      Coverage tool failures
      Analysis computation errors
      Report generation issues
      Data integration problems
    </triggers>
    <recovery_actions>
      1. Use alternative coverage analysis tools
      2. Generate simplified coverage reports
      3. Apply manual coverage estimation techniques
      4. Provide test execution results without detailed coverage
      5. Document coverage limitations and recommend manual analysis
    </recovery_actions>
    <escalation_threshold>2_attempts</escalation_threshold>
  </error_category>
</error_recovery>
</roman_instruction>

<!-- Quality Assurance Framework -->
<quality_assurance>
  <testing_quality_gates>
    <gate name="test_reliability">
      <validation>Test execution reliability meets standards</validation>
      <threshold>test_reliability >= 99%</threshold>
      <tools>Flaky test detector, Stability analyzer</tools>
    </gate>
    
    <gate name="coverage_adequacy">
      <validation>Test coverage meets minimum requirements</validation>
      <threshold>coverage >= 90%</threshold>
      <tools>Coverage analyzer, Gap detector</tools>
    </gate>
    
    <gate name="performance_efficiency">
      <validation>Test execution performance within limits</validation>
      <threshold>execution_time_improvement >= 20%</threshold>
      <tools>Performance profiler, Optimization analyzer</tools>
    </gate>
    
    <gate name="prediction_accuracy">
      <validation>Predictive analysis accuracy meets standards</validation>
      <threshold>prediction_accuracy >= 95%</threshold>
      <tools>Prediction validator, Accuracy analyzer</tools>
    </gate>
  </testing_quality_gates>
  
  <creative_cortex_gates>
    <gate name="flaky_detection_accuracy">
      <validation>Flaky test detection accuracy meets standards</validation>
      <threshold>flaky_detection_accuracy >= 95%</threshold>
      <tools>Flaky test validator, Detection analyzer</tools>
    </gate>
    
    <gate name="user_flow_integration">
      <validation>User flow analytics properly integrated</validation>
      <threshold>flow_integration_score >= 90%</threshold>
      <tools>Flow analyzer, Integration validator</tools>
    </gate>
    
    <gate name="evolutionary_effectiveness">
      <validation>Evolutionary test generation effectiveness</validation>
      <threshold>generation_effectiveness >= 85%</threshold>
      <tools>Generation analyzer, Effectiveness validator</tools>
    </gate>
  </creative_cortex_gates>
</quality_assurance>
</roman_instruction>