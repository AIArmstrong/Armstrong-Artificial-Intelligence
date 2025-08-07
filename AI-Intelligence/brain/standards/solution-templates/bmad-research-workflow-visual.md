# B-MAD Research Workflow Visual Guide

## 🔄 Complete Research Pipeline Flow

```mermaid
graph TB
    %% Phase 1: Initiation
    A[Research Request] --> B{Existing Solution Check}
    B -->|Found| C[Reference & Adapt]
    B -->|Not Found| D[Initialize Research]
    
    %% Lincoln's Axe Sharpening
    D --> E[🪓 Lincoln's Axe Sharpening<br/>75% Preparation]
    E --> E1[Gate 1: Context Clarity]
    E --> E2[Gate 2: Resource Readiness]
    E --> E3[Gate 3: Methodology Precision]
    E --> E4[Gate 4: Risk Mitigation]
    
    %% Multi-Agent Orchestration
    E1 & E2 & E3 & E4 --> F{All Gates Pass?}
    F -->|No| E
    F -->|Yes| G[🎭 Multi-Agent Activation]
    
    G --> G1[Artemis: Research Lead]
    G --> G2[Apollo: Architecture]
    G --> G3[Hephaestus: Validation]
    G --> G4[Athena: Strategy]
    G --> G5[Dionysus: Innovation]
    
    %% Research Execution
    G1 & G2 & G3 & G4 & G5 --> H[📚 Research Execution<br/>20% Strike]
    H --> H1[Parallel Tool Coordination]
    H --> H2[Evidence Collection]
    H --> H3[Cross-Validation]
    H --> H4[Pattern Recognition]
    
    %% Knowledge Preservation
    H1 & H2 & H3 & H4 --> I[🏛️ Athenaeum Storage]
    I --> I1[Repository Structure]
    I --> I2[Semantic Linking]
    I --> I3[Metadata Tagging]
    I --> I4[Version Control]
    
    %% Innovation Synthesis
    I1 & I2 & I3 & I4 --> J[💡 Innovation Synthesis]
    J --> J1[Pattern Extraction]
    J --> J2[Solution Templates]
    J --> J3[Breakthrough Protocols]
    J --> J4[Reusability Analysis]
    
    %% Implementation Handoff
    J1 & J2 & J3 & J4 --> K[🚀 Implementation Ready]
    K --> K1[CTR Task Generation]
    K --> K2[Dev Records]
    K --> K3[Quality Gates]
    K --> K4[Success Metrics]
    
    %% Feedback Loop
    K1 & K2 & K3 & K4 --> L[Implementation]
    L --> M[Results & Learning]
    M --> N[YAML Pattern Capture]
    N --> B
    
    %% Style Definitions
    classDef initiation fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef preparation fill:#fff3e0,stroke:#e65100,stroke-width:2px
    classDef agents fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef execution fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px
    classDef storage fill:#fce4ec,stroke:#880e4f,stroke-width:2px
    classDef innovation fill:#fff8e1,stroke:#f57f17,stroke-width:2px
    classDef implementation fill:#e0f2f1,stroke:#004d40,stroke-width:2px
    
    class A,B,C,D initiation
    class E,E1,E2,E3,E4,F preparation
    class G,G1,G2,G3,G4,G5 agents
    class H,H1,H2,H3,H4 execution
    class I,I1,I2,I3,I4 storage
    class J,J1,J2,J3,J4 innovation
    class K,K1,K2,K3,K4,L,M,N implementation
```

## 📊 Effort Distribution (Lincoln's Framework)

```mermaid
pie title Research Workflow Effort Distribution
    "Preparation (75%)" : 75
    "Execution (20%)" : 20
    "Refinement (5%)" : 5
```

## 🎯 Agent Responsibility Matrix

| Phase | Primary Agent | Support Agents | Key Responsibilities |
|-------|--------------|----------------|---------------------|
| **Initiation** | Hephaestus | Athena | B-MAD story creation, task breakdown |
| **Preparation** | Athena | All | Strategy design, resource coordination |
| **Research** | Artemis | Apollo, Dionysus | Evidence gathering, pattern recognition |
| **Storage** | Apollo | Hephaestus | Repository design, knowledge architecture |
| **Innovation** | Dionysus | Artemis, Athena | Breakthrough synthesis, pattern extraction |
| **Validation** | Hephaestus | Athena | Quality gates, B-MAD compliance |
| **Implementation** | Hephaestus | All | CTR tasks, development records |

## 🔍 Quality Gate Checkpoints

### Gate 1: Context Clarity (15% of Preparation)
```yaml
validation_criteria:
  - research_topic_defined: true
  - success_metrics_measurable: true
  - scope_boundaries_clear: true
  - dependencies_identified: true
minimum_score: 85
```

### Gate 2: Resource Readiness (35% of Preparation)
```yaml
validation_criteria:
  - mcp_servers_configured: [artemis, exa, ref, context7]
  - knowledge_sources_validated: true
  - similar_patterns_reviewed: true
  - tool_coordination_planned: true
minimum_score: 85
```

### Gate 3: Methodology Precision (25% of Preparation)
```yaml
validation_criteria:
  - research_approach_documented: true
  - evidence_standards_defined: true
  - quality_metrics_established: true
  - alternative_strategies_considered: true
minimum_score: 85
```

### Gate 4: Risk Mitigation (Final Preparation)
```yaml
validation_criteria:
  - potential_blockers_identified: true
  - contingency_plans_created: true
  - failure_detection_active: true
  - learning_capture_configured: true
minimum_score: 85
```

## 🏗️ Athenaeum Repository Structure

```
/research/[TOPIC]/
│
├── 📋 01-initiation/           [Context & Planning]
│   ├── research-brief.md       [Problem definition]
│   ├── success-metrics.yaml    [Measurable outcomes]
│   └── methodology.md          [Research approach]
│
├── 📊 02-raw-data/             [Evidence Collection]
│   ├── official-docs/          [Primary sources]
│   ├── evidence-matrix.yaml    [Data organization]
│   └── source-attribution.md   [Citation tracking]
│
├── 🔍 03-analysis/             [Validation & Insights]
│   ├── validation-report.md    [Quality assessment]
│   ├── confidence-scores.yaml  [Certainty metrics]
│   └── limitations.md          [Boundary documentation]
│
├── 💡 04-synthesis/            [Actionable Output]
│   ├── final-report.md         [Comprehensive findings]
│   ├── actionable-insights.md  [Implementation guide]
│   └── implementation-guide.md [Step-by-step process]
│
└── 🎯 05-patterns/             [Reusable Knowledge]
    ├── solution-template.md    [Reproducible approach]
    ├── reusable-patterns.yaml  [Pattern library]
    └── breakthrough-protocols.md [Innovation capture]
```

## 📈 Success Metrics Dashboard

```mermaid
graph LR
    subgraph "Research Quality Metrics"
        A[Evidence Depth<br/>Target: 30-100 pages] 
        B[Source Quality<br/>Target: 100% Official]
        C[Confidence Score<br/>Target: 70-95%]
    end
    
    subgraph "Pattern Capture Metrics"
        D[Patterns Extracted<br/>Target: 3+ per research]
        E[Reusability Rate<br/>Target: 80%+]
        F[Solution Templates<br/>Target: 1+ per research]
    end
    
    subgraph "Implementation Success"
        G[First Attempt Success<br/>Target: 95%]
        H[Time to Implementation<br/>Target: <48 hours]
        I[Knowledge Reuse<br/>Target: 60%+]
    end
    
    A & B & C --> J[Research Excellence Score]
    D & E & F --> K[Innovation Score]
    G & H & I --> L[Implementation Score]
    
    J & K & L --> M[Overall Success: 90%+]
```

## 🔄 Continuous Improvement Loop

1. **Execute Research** → Follow B-MAD framework
2. **Measure Results** → Track success metrics
3. **Capture Patterns** → Document in YAML
4. **Refine Process** → Update framework
5. **Share Knowledge** → Enhance templates
6. **Repeat Excellence** → Apply improvements

---

**Visual Guide Version**: 1.0  
**Framework Integration**: B-MAD Enhanced Research Workflow  
**Last Updated**: 2025-08-04