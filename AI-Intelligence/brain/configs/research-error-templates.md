# Research Command Error Templates

## Blocking Validation Error Templates

### CLAUDE_MD_NOT_LOADED
```
BLOCKING ERROR: Claude.md must be loaded before research execution.

Required Actions:
1. Read /mnt/c/Users/Brandon/AAI/CLAUDE.md
2. Load AI-Intelligence/brain/configs/command-protocols.md
3. Load AI-Intelligence/brain/configs/intelligence-defaults.md
4. Confirm system readiness before proceeding

This is a BLOCKING validation - execution cannot continue.
Research requires Claude.md for intelligence activation and research excellence standards.
```

### ALMANAC_NOT_LOADED
```
BLOCKING ERROR: AAI-SYSTEM-ALMANAC.yaml must be loaded for existing solution detection.

Required Actions:
1. Read /mnt/c/Users/Brandon/AAI/Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml
2. Initialize existing solution detection framework
3. Prepare pattern matching for similar research objectives
4. Enable duplicate prevention mechanisms

Almanac prevents duplicating existing research efforts and enables enhancement of existing solutions.
Without almanac integration, research may duplicate existing work.
```

### RESEARCH_OBJECTIVE_INVALID
```
BLOCKING ERROR: Research objective must be specified and scope-validated.

Required Actions:
1. Define clear research objective or enable interactive mode with --interactive
2. Validate research scope and complexity assessment
3. Determine research methodology (B-MAD, epistemological, comprehensive)
4. Initialize research context and metadata

Examples of valid research objectives:
- "Comprehensive analysis of AI-powered customer service solutions"
- "Market research for voice interface technologies in smart homes"
- "Technical architecture research for microservices deployment patterns"

Research requires well-defined objectives for effective execution.
```

### STANDARDS_NOT_LOADED
```
BLOCKING ERROR: Research standards must be loaded before execution.

Required Actions:
1. Load AI-Intelligence/brain/configs/command-protocols.md
2. Load AI-Intelligence/brain/configs/validation-gates.md
3. Load AI-Intelligence/brain/configs/error-templates.md
4. Initialize smart module loading protocol

Standards ensure consistent research quality and proper validation placement.
Without standards, research quality cannot be guaranteed.
```

### RESEARCH_QUALITY_BELOW_THRESHOLD
```
BLOCKING ERROR: Research quality below minimum threshold ({{current_confidence}}% < 75%).

Quality Issues Detected:
{{quality_issues}}

Recovery Actions Available:
1. Deploy secondary tools for research enhancement
2. Apply alternative research methodologies
3. Increase research depth targets and retry
4. Enable manual intervention mode for quality review

Current Quality Metrics:
- Content Depth: {{depth_score}}%
- Source Reliability: {{source_score}}%
- Knowledge Justification: {{justification_score}}%
- Actionability: {{actionability_score}}%

Research must meet AAI excellence standards (75% minimum confidence).
```

## Warning Templates

### EXISTING_SOLUTIONS_FOUND
```
WARNING: Existing solutions detected for similar research objective.

Existing Solutions Found:
{{existing_solutions_list}}

Recommendations:
1. Review existing solutions to avoid duplication
2. Consider enhancing existing research vs new research
3. Define differentiation strategy for new research angle
4. Enable comparison mode for gap analysis

You can proceed with new research, but consider building upon existing work for efficiency.
```

### LOW_CONFIDENCE_OBJECTIVE
```
WARNING: Research objective confidence below optimal threshold ({{confidence}}% < 85%).

Objective Quality Issues:
- Clarity: {{clarity_score}}/25
- Scope: {{scope_score}}/25
- Methodology Fit: {{methodology_score}}/25
- Novelty: {{novelty_score}}/25

Recommendations:
1. Use --interactive mode for objective refinement
2. Narrow scope for better focus
3. Review existing solutions for differentiation
4. Consider methodology adjustment

Research can proceed but may benefit from objective refinement.
```

### LOW_CONFIDENCE_TOOLS
```
WARNING: Tool selection confidence below optimal threshold ({{confidence}}% < 90%).

Tool Selection Issues:
{{tool_issues}}

Recommendations:
1. Consider manual tool selection or methodology adjustment
2. Review MCP server availability and configuration
3. Adjust research type classification if needed
4. Enable fallback tools for critical research areas

Research will proceed with selected tools but monitoring recommended.
```

### LOW_SYNTHESIS_CONFIDENCE
```
WARNING: Research synthesis confidence below optimal threshold ({{confidence}}% < 85%).

Synthesis Issues:
{{synthesis_issues}}

Recommendations:
1. Consider additional research or methodology adjustment
2. Review conflicting findings for resolution
3. Apply alternative synthesis algorithms
4. Enable manual review of synthesis results

Research synthesis completed but may benefit from additional validation.
```

## Recovery Action Templates

### TOOL_COORDINATION_RECOVERY
```
RECOVERY: Tool coordination failure detected - applying recovery strategy.

Failed Tools: {{failed_tools}}
Recovery Actions:
1. Applying exponential backoff and retry tool deployment
2. Reducing concurrent tool count and retrying batch
3. Switching to alternative tool configuration
4. Falling back to single-tool research mode

If recovery fails after 3 attempts, manual intervention will be required.
```

### METHODOLOGY_FALLBACK
```
RECOVERY: B-MAD methodology template loading failed - applying fallback.

Template Load Errors: {{template_errors}}
Fallback Actions:
1. Using generic research template instead of specific B-MAD template
2. Maintaining methodology principles without template structure
3. Adding manual methodology checkpoints
4. Enabling template-free research mode

Research will proceed with fallback methodology but may lack some B-MAD benefits.
```

### INTEGRATION_PREPARATION_FALLBACK
```
RECOVERY: Integration preparation failed - providing standalone research.

Integration Issues: {{integration_issues}}
Fallback Actions:
1. Generating basic integration recommendations without PRP
2. Creating manual integration steps document
3. Providing research artifacts without integration planning
4. Enabling standalone research mode without workflow integration

Research artifacts will be available but may require manual integration with other AAI workflows.
```

## Success Templates

### RESEARCH_INITIALIZATION_SUCCESS
```
SUCCESS: Research system initialized successfully.

System Status:
✅ Claude.md loaded and research intelligence activated
✅ AAI-SYSTEM-ALMANAC.yaml loaded for existing solution detection
✅ Standards loaded from AI-Intelligence/brain/configs/
✅ Research context established with {{confidence}}% confidence

Research Objective: {{objective}}
Methodology: {{methodology}}
Estimated Depth: {{depth_target}} pages
Expected Completion: {{estimated_time}} minutes

Research planning ready to proceed.
```

### RESEARCH_EXECUTION_SUCCESS
```
SUCCESS: Research execution completed successfully.

Results Summary:
✅ Research depth achieved: {{depth_achieved}}/{{depth_target}} pages
✅ Confidence score: {{confidence_score}}%
✅ Tools deployed: {{tools_used}}
✅ Methodology compliance: {{methodology_compliance}}%

Quality Metrics:
- Content Depth: {{depth_score}}%
- Source Reliability: {{source_score}}%
- Knowledge Justification: {{justification_score}}%
- Actionability: {{actionability_score}}%

Research artifacts generated and ready for integration.
```

### INTEGRATION_PREPARATION_SUCCESS
```
SUCCESS: Integration preparation completed successfully.

Integration Status:
✅ PRP readiness score: {{prp_readiness}}%
✅ Standards documentation updated
✅ Follow-up tasks generated
✅ Workflow coordination prepared

Next Steps Available:
{{next_steps}}

Research ready for seamless integration with AAI workflows.
```

## Interactive Mode Templates

### OBJECTIVE_REFINEMENT_PROMPT
```
INTERACTIVE: Research objective refinement in progress.

Please provide additional details for your research objective:

1. What specific problem are you trying to solve or understand?
   Current: {{current_objective}}

2. What is the intended outcome or deliverable from this research?
   (e.g., market analysis, technical specification, competitive landscape)

3. Are there any constraints, timeframes, or specific methodologies to consider?
   (e.g., focus on 2024 data, exclude certain competitors, B-MAD methodology)

4. What level of depth is required?
   (quick overview, comprehensive analysis, expert-level deep dive)

5. Are there specific domains, technologies, or areas to focus on or exclude?
   (e.g., focus on enterprise solutions, exclude consumer market)

Respond with your refinements, or type 'continue' to proceed with current objective.
```

### EXISTING_SOLUTIONS_REVIEW_PROMPT
```
INTERACTIVE: Existing solutions detected - please review.

Similar Research Found:
{{existing_solutions}}

Options:
1. ENHANCE - Build upon existing research (recommended for efficiency)
2. DIFFERENTIATE - Continue with new research but focus on gaps
3. PROCEED - Continue with original research plan
4. CANCEL - Review existing solutions and restart

Please select option (1-4) or describe your preference:
```