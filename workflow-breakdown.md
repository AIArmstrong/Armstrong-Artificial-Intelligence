# AAI Command Workflows - Simple Breakdown

*Like explaining to a 10-year-old how AAI actually works*

## 🎯 What This Document Does

This explains the REAL workflows that happen when you type commands in AAI. Not fancy theory - just "when I type X, what actually happens step by step?"

---

## 📋 Command Categories

### 1. Protocol Commands (v2i, etc.)
### 2. Research Commands (/analyze, /research, etc.) 
### 3. Build Commands (/build, /implement)
### 4. System Commands (/log, /status)

---

## 🔍 V2I Protocol Workflow (Vision to Implementation)

**What it does:** Takes an idea and turns it into working code

**Simple Flow:**
```
User types idea --> V2I detects trigger --> Breaks down idea --> Creates plan --> Writes code --> Tests code --> Done
```

**Detailed Steps:**
1. **Input Detection** 
   - User gives an idea or vision
   - V2I protocol recognizes this needs implementation
   - WHY: So we know to start the implementation process

2. **Vision Analysis**
   - Break the idea into smaller pieces
   - Figure out what technologies are needed
   - WHY: Big ideas are too hard, small pieces are manageable

3. **Planning Phase**
   - Create step-by-step plan
   - Choose the right tools and modules
   - WHY: Without a plan, we'll build the wrong thing

4. **Implementation Phase**
   - Write the actual code
   - Create files and folders
   - WHY: This is where the magic happens - vision becomes reality

5. **Testing Phase**
   - Make sure it works
   - Fix any problems
   - WHY: Broken code is useless code

6. **Completion**
   - Show the user what was built
   - Update system records
   - WHY: User needs to know it's done and system needs to remember

---

## 🔬 /analyze Command Workflow

**What it does:** Deep research and analysis of any topic

**Simple Flow:**
```
User asks question --> Load research modules --> Search multiple sources --> Combine findings --> Present report
```

**Detailed Steps:**
1. **Question Intake**
   - User types `/analyze [topic]`
   - System captures the question
   - WHY: We need to know what to research

2. **Module Loading**
   - Load Sequential Thinking module
   - Load Research modules (Context7, REF, EXA)
   - WHY: Different modules are good at different things

3. **Multi-Source Research**
   - Search official documentation (REF)
   - Search web and papers (EXA)
   - Search internal knowledge (Context7)
   - WHY: More sources = better, more complete answers

4. **Analysis Processing**
   - Use Sequential Thinking to process findings
   - Connect dots between different sources
   - WHY: Raw data isn't useful - we need insights

5. **Report Generation**
   - Create structured report
   - Include confidence scores
   - WHY: User needs clear, actionable information

---

## 🏗️ /build Command Workflow

**What it does:** Builds complete features or systems

**Simple Flow:**
```
User specifies what to build --> Plan architecture --> Create files --> Write code --> Test everything --> Deploy
```

**Detailed Steps:**
1. **Build Request**
   - User types `/build [feature]`
   - System understands what needs building
   - WHY: We need clear requirements

2. **Architecture Planning**
   - Design the system structure
   - Choose technologies and patterns
   - WHY: Good structure makes everything easier later

3. **File Creation**
   - Create necessary files and folders
   - Set up the project structure
   - WHY: Code needs a place to live

4. **Code Implementation**
   - Write the actual functionality
   - Follow AAI coding standards
   - WHY: This is where the feature comes to life

5. **Testing & Validation**
   - Run tests to make sure it works
   - Check against requirements
   - WHY: We promised it would work - let's make sure

6. **Integration & Deployment**
   - Connect to existing systems
   - Make it available for use
   - WHY: Isolated code helps nobody

---

## 📊 /log Command Workflow

**What it does:** Shows system status and logs

**Simple Flow:**
```
User types /log --> Check all system files --> Read current status --> Format for display --> Show user
```

**Detailed Steps:**
1. **Command Recognition**
   - System sees `/log` command
   - Triggers status gathering process
   - WHY: User wants to know what's happening

2. **File System Scan**
   - Check queue.json for pending tasks
   - Check status.md for current state
   - Check logs for recent activity
   - WHY: Status is stored in different places

3. **Data Aggregation**
   - Combine all status information
   - Calculate summary metrics
   - WHY: Raw files are hard to understand

4. **Format & Display**
   - Make it readable for humans
   - Show most important stuff first
   - WHY: Information is only useful if you can understand it

---

## 🧠 Intelligence Module Integration Workflow

**What it does:** Automatically loads smart modules when needed

**Simple Flow:**
```
Command starts --> Check what modules are needed --> Load required modules --> Execute with intelligence --> Return enhanced results
```

**Detailed Steps:**
1. **Trigger Detection**
   - Any command starts executing
   - System checks CLAUDE.md for intelligence triggers
   - WHY: Some tasks need extra brain power

2. **Module Selection**
   - Smart Module Loading identifies needed modules
   - Loads Context7, REF, Sequential, etc. as needed
   - WHY: Right tool for the right job

3. **Context Preparation**
   - Gather relevant information for modules
   - Prepare prompts and parameters
   - WHY: Modules need context to be useful

4. **Enhanced Execution**
   - Run the original command with intelligence boost
   - Modules provide additional capabilities
   - WHY: Smart commands are better than dumb commands

5. **Result Enhancement**
   - Combine module outputs with main results
   - Provide richer, more complete responses
   - WHY: User gets better value from intelligent system

---

## 📝 XML Workflow Example

Here's how a workflow looks in structured XML format:

```xml
<workflow id="v2i-protocol" name="Vision to Implementation">
    <description>Transforms user vision into working implementation</description>
    
    <trigger>
        <pattern>User provides implementation request</pattern>
        <keywords>build, create, implement, make</keywords>
    </trigger>
    
    <steps>
        <step id="1" name="Input Detection">
            <action>Parse user request</action>
            <purpose>Understand what needs to be built</purpose>
            <output>Structured requirements</output>
        </step>
        
        <step id="2" name="Vision Analysis">
            <action>Break down vision into components</action>
            <purpose>Make complex ideas manageable</purpose>
            <dependencies>step-1</dependencies>
            <modules>sequential-thinking, analysis-tools</modules>
            <output>Component breakdown</output>
        </step>
        
        <step id="3" name="Planning Phase">
            <action>Create implementation plan</action>
            <purpose>Define clear path to completion</purpose>
            <dependencies>step-2</dependencies>
            <output>Detailed plan with steps</output>
        </step>
        
        <step id="4" name="Implementation">
            <action>Execute the plan</action>
            <purpose>Build the actual solution</purpose>
            <dependencies>step-3</dependencies>
            <tools>code-generation, file-system, testing</tools>
            <output>Working implementation</output>
        </step>
        
        <step id="5" name="Validation">
            <action>Test and verify</action>
            <purpose>Ensure solution meets requirements</purpose>
            <dependencies>step-4</dependencies>
            <output>Verified, working solution</output>
        </step>
    </steps>
    
    <success_criteria>
        <criterion>User requirements fully met</criterion>
        <criterion>Code passes all tests</criterion>
        <criterion>Solution is properly documented</criterion>
    </success_criteria>
</workflow>
```

---

## 🎯 Key Patterns in AAI Workflows

### 1. **Input → Process → Output**
Every workflow starts with input, does something with it, gives back results

### 2. **Module Loading**
Complex tasks automatically load the right brain modules

### 3. **Multi-Step Processing**
Big tasks get broken into smaller, manageable steps

### 4. **Validation & Feedback**
Every workflow checks its work and tells you what happened

### 5. **Context Awareness**
Workflows use previous information to make better decisions

---

## 🚀 How to Replicate This for New Workflows

1. **Identify the Purpose** - What does this workflow actually do?
2. **Map the Steps** - What happens first, second, third?
3. **Find the Triggers** - When should this workflow run?
4. **Define Inputs/Outputs** - What goes in, what comes out?
5. **Choose Modules** - What brain power does it need?
6. **Add Validation** - How do we know it worked?
7. **Write XML** - Structure it like the example above

---

## 💡 Pro Tips for Understanding Workflows

- **Follow the data** - Track what information flows where
- **Ask "Why?"** - Every step should have a clear purpose
- **Look for patterns** - Similar workflows do similar things
- **Test the flow** - Walk through it step by step
- **Keep it simple** - Complex workflows are hard workflows

---

*This document shows you the REAL workflows that power AAI. Now you can see how the magic actually works!*