# AAI Critical Week Sprint - Visual Workflow Chart

## Chronological Task Dependencies (July 28 - August 1, 2025)

```mermaid
graph TD
    %% MONDAY FOUNDATION
    A[Monday Setup Complete] --> B[Configure Exa MCP Server]
    A --> C[Configure Jina MCP Server]
    
    %% TUESDAY - AGENT FOUNDATION
    B --> D[Create Athena Documentation ✓]
    C --> E[Create Artemis Documentation ✓]
    D --> F[Test Athena Mathematical Reasoning]
    E --> G[Test Artemis Web Research]
    F --> H[Update Agent.md with OpenRouter]
    G --> H
    H --> I[Create Apollo Documentation]
    I --> J[Research Gemini for Artemis]
    
    %% WEDNESDAY - MCP & HOOKS
    B --> K[Configure Sequential MCP Server]
    C --> L[Configure Magic MCP Server]
    K --> M[Test All MCP Servers Integration]
    L --> M
    M --> N[Configure Hooks System]
    N --> O[Test Hooks Triggering]
    N --> P[Update Claude.md with Preaction Hooks]
    O --> Q[Implement Almanac Timestamp Tracking]
    P --> Q
    Q --> R[Incorporate Visual Knowledge Graph]
    
    %% THURSDAY - COMMAND REWORK
    M --> S[Rework /analyze Command XML]
    M --> T[Rework /research Command XML]
    S --> U[Rework /implement Command XML]
    T --> U
    U --> V[Rework /build Command XML]
    S --> W[Rework /generate-prp Command XML]
    W --> X[Create /idea Command Workflow]
    X --> Y[Restore Apollo/Dionysus Synthesis]
    V --> Z[Test All Reworked Commands]
    Y --> Z
    
    %% FRIDAY - PROTOCOL IMPLEMENTATION
    Z --> AA[Design /protocol:I2I Workflow]
    AA --> BB[Implement /protocol:I2I Command]
    BB --> CC[Test /protocol:I2I End-to-End]
    AA --> DD[Design Multi-Video Architecture]
    BB --> EE[Create AAI Idea Capture Terminal]
    CC --> FF[Document Protocol Success]
    EE --> GG[Create Unified Task Routing]
    FF --> HH[Week Sprint Retrospective]
    GG --> HH
    
    %% STYLING
    classDef completed fill:#4CAF50,stroke:#2E7D32,color:#fff
    classDef critical fill:#F44336,stroke:#C62828,color:#fff
    classDef inProgress fill:#FF9800,stroke:#F57C00,color:#fff
    classDef pending fill:#2196F3,stroke:#1565C0,color:#fff
    classDef manual fill:#9C27B0,stroke:#6A1B9A,color:#fff
    
    %% APPLY STYLES
    class D,E completed
    class B,C,F,G,K,L manual
    class H,I,J,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,AA,BB,CC,DD,EE,FF,GG,HH pending
```

## Critical Path Analysis

### **Phase 1: Foundation Prerequisites** (Tuesday Morning)
```mermaid
graph LR
    A[Manual: Configure Exa] --> B[Manual: Configure Jina]
    B --> C[Agent Testing Ready]
    
    classDef manual fill:#9C27B0,stroke:#6A1B9A,color:#fff
    class A,B manual
```

### **Phase 2: Agent Testing Chain** (Tuesday)
```mermaid
graph TD
    A[Athena Documentation ✓] --> B[Test Athena Math Reasoning]
    C[Artemis Documentation ✓] --> D[Test Artemis Web Research]
    B --> E[OpenRouter Integration]
    D --> E
    E --> F[Apollo Documentation]
    F --> G[Gemini Research]
    
    classDef completed fill:#4CAF50,stroke:#2E7D32,color:#fff
    classDef pending fill:#2196F3,stroke:#1565C0,color:#fff
    
    class A,C completed
    class B,D,E,F,G pending
```

### **Phase 3: MCP Infrastructure Chain** (Wednesday)
```mermaid
graph TD
    A[Exa + Jina Configured] --> B[Sequential MCP Config]
    A --> C[Magic MCP Config]
    B --> D[Test All MCP Servers]
    C --> D
    D --> E[Hooks System Config]
    E --> F[Test Hooks + Claude.md Updates]
    F --> G[Almanac + Knowledge Graph]
    
    classDef manual fill:#9C27B0,stroke:#6A1B9A,color:#fff
    classDef pending fill:#2196F3,stroke:#1565C0,color:#fff
    
    class B,C,E manual
    class D,F,G pending
```

### **Phase 4: Command Rework Pipeline** (Thursday)
```mermaid
graph TD
    A[MCP Servers Ready] --> B[/analyze XML]
    A --> C[/research XML]
    B --> D[/implement XML]
    C --> D
    D --> E[/build XML]
    B --> F[/generate-prp XML]
    F --> G[/idea Command]
    G --> H[Apollo/Dionysus Synthesis]
    E --> I[Test All Commands]
    H --> I
    
    classDef pending fill:#2196F3,stroke:#1565C0,color:#fff
    class A,B,C,D,E,F,G,H,I pending
```

### **Phase 5: Protocol Implementation** (Friday)
```mermaid
graph TD
    A[All Commands Ready] --> B[Design I2I Workflow]
    B --> C[Implement I2I Command]
    B --> D[Multi-Video Architecture]
    C --> E[Test I2I End-to-End]
    C --> F[Idea Capture Terminal]
    E --> G[Document Success]
    F --> H[Unified Task Routing]
    G --> I[Sprint Retrospective]
    H --> I
    
    classDef pending fill:#2196F3,stroke:#1565C0,color:#fff
    class A,B,C,D,E,F,G,H,I pending
```

## Blocking Dependencies

### **🔴 Critical Blockers**
1. **Exa MCP Configuration** → Blocks Artemis testing → Blocks Wednesday MCP validation
2. **Jina MCP Configuration** → Blocks Artemis web research → Blocks research command rework
3. **MCP Server Validation** → Blocks all command rework → Blocks protocol implementation

### **⚠️ Secondary Dependencies**
1. **Agent Testing** → Must complete before command rework
2. **Command Rework** → Must complete before protocol implementation
3. **Hooks Configuration** → Must complete before protocol testing

## Daily Success Gates

### **Tuesday Gate**: Agents + MCP Foundation
- ✅ Athena Documentation Complete
- ✅ Artemis Documentation Complete  
- 🔴 Exa MCP Server Configured (MANUAL REQUIRED)
- 🔴 Jina MCP Server Configured (MANUAL REQUIRED)
- 🔴 Agent Testing Complete

### **Wednesday Gate**: Infrastructure Ready
- 🔴 All MCP Servers Functional
- 🔴 Hooks System Operational
- 🔴 Claude.md Preaction Hooks Active

### **Thursday Gate**: Commands Operational
- 🔴 All Commands Use XML Format
- 🔴 Sub-Agent Orchestration Working
- 🔴 Apollo/Dionysus Synthesis Restored

### **Friday Gate**: Protocol Complete
- 🔴 /protocol:I2I Fully Functional
- 🔴 End-to-End Workflow Tested
- 🔴 Zero Manual Intervention Required

## Resource Allocation

```mermaid
gantt
    title AAI Critical Week Sprint Timeline
    dateFormat  YYYY-MM-DD
    section Tuesday
    Exa Config (Manual)      :manual1, 2025-07-29, 2h
    Jina Config (Manual)     :manual2, 2025-07-29, 2h
    Test Athena             :test1, after manual1, 4h
    Test Artemis            :test2, after manual2, 4h
    
    section Wednesday
    Sequential Config       :manual3, 2025-07-30, 2h
    Magic Config           :manual4, 2025-07-30, 2h
    Test All MCP          :test3, after manual3, 3h
    Configure Hooks       :manual5, after test3, 3h
    
    section Thursday
    Rework Commands       :dev1, 2025-07-31, 6h
    Test Commands         :test4, after dev1, 2h
    
    section Friday
    Implement Protocol    :dev2, 2025-08-01, 6h
    Test Protocol         :test5, after dev2, 2h
```