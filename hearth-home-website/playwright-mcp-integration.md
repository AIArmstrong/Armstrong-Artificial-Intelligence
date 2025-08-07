# Playwright MCP Integration Guide for Hearth & Home Website

## Temporal Orchestration Overview
**Coordinator**: Chronos  
**Primary Agent**: Hephaestus (Technical Testing, 0.85 confidence)  
**Visual Agent**: Geometrix (Visual Testing, 0.80 confidence)  
**Research Agent**: Artemis (Best Practices, 0.70 confidence)

## Test Suite Architecture

### 1. Core Test Categories

#### Technical Tests (Hephaestus)
- **Form Interactions**: Validate all form fields, submission flow, validation
- **Animation Performance**: Measure timing, FPS, paint metrics
- **Magnetic Button Effects**: Test hover interactions, magnetic pull behavior
- **3D Card Transformations**: Validate perspective, transforms, transitions

#### Visual Tests (Geometrix)
- **Responsive Design**: Test across 4 viewports (Mobile, Tablet, Desktop, Wide)
- **Glass Morphism Effects**: Validate backdrop filters, transparency, borders
- **Screenshot Capture**: Full-page and element-specific visual regression
- **Animation Capture**: Record state changes during interactions

#### Best Practices (Artemis)
- **Accessibility Compliance**: WCAG validation, ARIA labels, color contrast
- **SEO Optimization**: Meta tags, Open Graph, structured data
- **Cross-Browser Compatibility**: Chromium, Firefox, WebKit testing

### 2. Playwright MCP Commands

```javascript
// Core MCP Actions Available
{
  "navigate": { url, waitUntil },
  "screenshot": { path, fullPage, selector },
  "click": { selector, force, delay },
  "fill": { selector, value },
  "hover": { selector, force },
  "scroll": { selector, position },
  "evaluate": { script, args },
  "set_viewport": { width, height },
  "launch_browser": { browser, headless }
}
```

### 3. Test Execution Flow

```python
# Parallel Execution Groups
Group 1: Hephaestus Technical Tests
- test_form_interactions()
- test_animation_performance()  
- test_magnetic_buttons()

Group 2: Geometrix Visual Tests
- test_glass_morphism_effects()
- test_3d_card_effects()
- test_responsive_design() [4 viewports]

Group 3: Artemis Best Practices
- test_accessibility_compliance()
- test_seo_optimization()

Sequential Tests:
- test_complete_user_journey()
- test_cross_browser_compatibility()
```

## Implementation Instructions

### Setup Requirements

1. **Install Playwright MCP Server**
```bash
npm install -g @modelcontextprotocol/server-playwright
```

2. **Configure MCP in Claude Desktop**
```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-playwright"],
      "env": {
        "PLAYWRIGHT_HEADLESS": "false"
      }
    }
  }
}
```

### Running the Test Suite

1. **Start Website Server**
```bash
cd C:\Users\Brandon\AAI\hearth-home-website
start-website.bat
```

2. **Execute Test Suite**
```bash
python playwright-mcp-test-suite.py
```

3. **Review Results**
- Check `playwright-mcp-test-report.json` for detailed results
- Review screenshots in `test-screenshots/` directory
- Analyze divine assessment and recommendations

## Key Testing Scenarios

### 1. Form Submission Flow
- Navigate to homepage
- Fill property address
- Select property type
- Enter contact information
- Submit and validate response

### 2. Animation Performance
- Measure parallax scroll performance
- Validate reveal animations trigger
- Test loading animations
- Check counter animations

### 3. Visual Regression
- Capture baseline screenshots
- Compare after interactions
- Validate responsive breakpoints
- Check glass morphism rendering

### 4. User Journey
1. Landing page arrival
2. Scroll to "How It Works"
3. View testimonials
4. Fill cash offer form
5. Submit and confirm

## Expected Deliverables

### Test Report Structure
```json
{
  "execution_timestamp": "ISO-8601",
  "test_summary": {
    "total_tests": 15,
    "passed": 14,
    "failed": 1,
    "success_rate": "93.3%"
  },
  "agent_performance": {
    "hephaestus": { "total": 6, "passed": 6, "avg_confidence": 0.85 },
    "geometrix": { "total": 6, "passed": 5, "avg_confidence": 0.78 },
    "artemis": { "total": 3, "passed": 3, "avg_confidence": 0.70 }
  },
  "divine_assessment": {
    "overall_grade": "EXCELLENT",
    "confidence_score": 0.79,
    "temporal_efficiency": "OPTIMAL",
    "recommendations": []
  }
}
```

### Screenshot Artifacts
- `responsive_mobile_*.png`
- `responsive_tablet_*.png`
- `responsive_desktop_*.png`
- `glass_morphism_*.png`
- `3d_card_hover_*.png`
- `journey_1_landing_*.png`
- `journey_2_testimonial_*.png`
- `journey_3_submitted_*.png`
- `browser_chromium_*.png`
- `browser_firefox_*.png`
- `browser_webkit_*.png`

## Performance Benchmarks

### Target Metrics
- **Page Load**: < 3 seconds
- **Animation FPS**: > 30 fps
- **First Paint**: < 1.5 seconds
- **Form Submission**: < 2 seconds
- **Accessibility Score**: > 90%
- **SEO Score**: > 80%

### Success Criteria
- All forms functional and validating
- Animations smooth across viewports
- Glass morphism effects rendering correctly
- 3D cards transforming on hover
- Magnetic buttons responding to cursor
- No accessibility violations
- Cross-browser compatibility verified

## Troubleshooting

### Common Issues
1. **MCP Connection Failed**: Ensure Playwright server is running
2. **Screenshots Missing**: Check write permissions in test directory
3. **Animations Not Triggering**: Verify JavaScript is enabled
4. **Form Validation Errors**: Check selector accuracy
5. **Browser Launch Failed**: Verify browser binaries installed

### Debug Commands
```python
# Enable verbose logging
orchestrator.log("debug", "message", "info")

# Capture console errors
await execute_playwright_command({
  "action": "on_console",
  "params": {"callback": "log_errors"}
})

# Take debug screenshot
await execute_playwright_command({
  "action": "screenshot",
  "params": {"path": "debug.png", "full_page": True}
})
```

## Divine Assessment Grading

- **DIVINE**: 95%+ success rate, all critical tests passing
- **EXCELLENT**: 85-94% success rate, minor issues only
- **GOOD**: 70-84% success rate, some improvements needed
- **NEEDS_IMPROVEMENT**: <70% success rate, significant issues

## Next Steps

1. Run initial test suite to establish baseline
2. Address any failing tests or recommendations
3. Implement visual regression baseline captures
4. Set up continuous testing pipeline
5. Monitor performance metrics over time

---

*Orchestrated with divine temporal precision by Chronos*  
*Technical excellence delivered by Hephaestus, Geometrix, and Artemis*