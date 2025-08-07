# 🚀 AAI Domain Migration Quick Reference Checklist

**Execution Time**: 2 hours | **Success Rate**: 95%+ | **Based on**: WRE Migration (96% success)

## ⚡ Pre-Migration Preparation (5 minutes)

### **Domain Validation**
- [ ] Market opportunity >$10M validated
- [ ] Competitive window >12 months confirmed  
- [ ] Technical feasibility >90% assessed
- [ ] Domain name chosen: `[DomainName]`
- [ ] Target directory: `/mnt/c/Users/Brandon/[DomainName]/`

### **Workflow Definition**
- [ ] Domain workflows identified (3-5 stages)
- [ ] Business processes mapped
- [ ] Success metrics defined
- [ ] Agent specialization planned

---

## 📁 Phase 1: Planning & Structure (15 minutes)

### **Directory Creation**
```bash
mkdir -p /mnt/c/Users/Brandon/[DomainName]/{core/{agents,research,learning,orchestration,standards},domain/{research,docs,n8n-workflows},operations/{deployment,monitoring,compliance},.claude/{agents,commands,hooks,templates}}
```

### **Business Documentation Prep**
- [ ] Market research summary ready
- [ ] Competitive analysis prepared  
- [ ] Revenue projections calculated
- [ ] Success KPIs defined

---

## 🔧 Phase 2: Infrastructure Migration (30 minutes)

### **Critical Infrastructure Transfer**
```bash
# Complete .claude directory - MUST BE COMPLETE
cp -r /mnt/c/Users/Brandon/AAI/.claude/* /mnt/c/Users/Brandon/[DomainName]/.claude/

# CRITICAL: Fix WSL integration after copy
cd /mnt/c/Users/Brandon/[DomainName]
sed -i 's|powershell.exe.*|bash "$CLAUDE_PROJECT_DIR/.claude/hooks/trigger_sound.sh"|g' .claude/settings.local.json
sed -i 's|C:\\\\Users\\\\Brandon|/mnt/c/Users/Brandon|g' .claude/settings.local.json
sed -i 's|CLAUDE.md|CLAUDE-[ACRONYM].md|g' .claude/settings.local.json

# Core intelligence modules
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/intelligence_layer/research_orchestrator.py /mnt/c/Users/Brandon/[DomainName]/core/research/
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/intelligence_layer/cognitive_load_tracker.py /mnt/c/Users/Brandon/[DomainName]/core/research/
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/intelligence_layer/learning_relevance_scorer.py /mnt/c/Users/Brandon/[DomainName]/core/learning/

# Orchestration modules  
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/orchestration_layer/chronos_coordinator.py /mnt/c/Users/Brandon/[DomainName]/core/orchestration/
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/orchestration_layer/superclaude_compression.py /mnt/c/Users/Brandon/[DomainName]/core/orchestration/

# Complete learning system - CRITICAL
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning /mnt/c/Users/Brandon/[DomainName]/core/learning/

# Complete standards library
cp -r /mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/standards /mnt/c/Users/Brandon/[DomainName]/core/standards

# MCP and configuration
cp /mnt/c/Users/Brandon/AAI/.mcp.json /mnt/c/Users/Brandon/[DomainName]/.mcp.json
```

### **Verification Checklist**
- [ ] `.claude/` directory: 7+ subdirectories, 50+ files
- [ ] `agents/` directory: 7+ agent files
- [ ] `commands/` directory: 35+ command files
- [ ] `hooks/` directory: 4+ hook files including `enhanced_yaml_learning_hook.py`
- [ ] `feedback-learning/` directory: 18+ YAML files
- [ ] `standards/` directory: Complete solution templates
- [ ] `.mcp.json`: MCP server configurations present

---

## 📝 Phase 3: Domain Specialization (45 minutes)

### **CLAUDE.md Transformation**
- [ ] Copy `/mnt/c/Users/Brandon/AAI/CLAUDE.md` to `/mnt/c/Users/Brandon/[DomainName]/CLAUDE-[DOMAIN].md`
- [ ] Update Prime Directive: `[Domain] Development Platform`
- [ ] Replace "Project Awareness" → "[Domain] Domain Awareness"  
- [ ] Add domain-specific workflow stages
- [ ] Update performance metrics for domain
- [ ] Add business context and market intelligence section
- [ ] Define domain-specific agent roles

### **System Almanac Creation**
```yaml
# Create [DOMAIN]-SYSTEM-ALMANAC.yaml with:
metadata:
  system_name: "[Domain] Automation Platform"
  domain: "[domain_context]"
  market_opportunity: "$X-Y market size"
  competitive_window: "X-Y months"
  
# Include: project architecture, domain implementation, success metrics
```

### **Task Repository Initialization**
- [ ] Create `Tasks/Task_Repository.md` with domain context
- [ ] Define Phase 1-3 development priorities
- [ ] Set business success metrics  
- [ ] Document sprint structure and milestones

### **Setup Instructions**
- [ ] Create `[DOMAIN]-SETUP-INSTRUCTIONS.md`
- [ ] Include system awareness protocol
- [ ] Document agent coordination setup
- [ ] Provide business context overview
- [ ] Add validation commands and checklists

---

## 🎯 Phase 4: Customization & Integration (15 minutes)

### **Agent Specialization**
- [ ] Review all 7 agent roles for domain context
- [ ] Update agent descriptions in `.claude/agents/` if needed
- [ ] Define domain-specific coordination protocols
- [ ] Test cross-project agent coordination

### **MCP Configuration**
- [ ] Validate EXA server for market research
- [ ] Configure Sequential for complex domain analysis
- [ ] Test Context7 for internal documentation
- [ ] Verify REF for external API documentation

### **Domain Structure**
- [ ] Create workflow-specific directories in `domain/`
- [ ] Organize research by domain topics
- [ ] Set up integration points for domain APIs
- [ ] Prepare documentation structure

---

## ✅ Phase 5: Validation & Testing (10 minutes)

### **System Integration Tests**
```bash
# Test from new domain directory
cd /mnt/c/Users/Brandon/[DomainName]

# Verify agent access
ls .claude/agents/  # Should show 7+ agents

# Test learning system  
ls core/learning/feedback-learning/  # Should show 18+ YAML files

# Validate commands
ls .claude/commands/  # Should show 35+ commands

# MCP connectivity
# Test with: /analyze or /research command
```

### **Cross-Project Coordination Test**
```bash
# From AAI directory, test access to domain files
cd /mnt/c/Users/Brandon/AAI
# AAI agents should access domain project files seamlessly
```

### **Success Validation Scoring**
- [ ] Infrastructure deployment: 95%+
- [ ] Domain specialization: 90%+
- [ ] Integration effectiveness: 92%+
- [ ] Documentation completeness: 95%+
- [ ] **Overall readiness: 94%+ = READY FOR DEVELOPMENT**

---

## 📋 Phase 6: Documentation & Handoff (5 minutes)

### **Final Documentation**
- [ ] `README.md` with domain overview and business opportunity
- [ ] Complete almanac with market intelligence
- [ ] Task repository with development roadmap
- [ ] Setup instructions for new Claude instances

### **Knowledge Transfer**
- [ ] Business opportunity summary documented
- [ ] Market positioning and competitive analysis
- [ ] Technical architecture overview
- [ ] Success metrics and validation criteria

---

## 🚨 Common Issues & Quick Fixes

### **Missing Components**
- **Learning system not working**: Verify complete `feedback-learning/` directory copy
- **Agents not responding**: Check `.claude/agents/` directory completeness  
- **Commands failing**: Validate `settings.local.json` and `commands/` directory
- **MCP connectivity issues**: Test `.mcp.json` server configurations
- **Windows/WSL Path Issues**: **CRITICAL** - Replace Windows paths with WSL paths in `settings.local.json`
- **PowerShell Hook Failures**: Replace `powershell.exe` with `bash` commands for WSL compatibility

### **Domain Specialization Issues**
- **Generic responses**: Ensure `CLAUDE-[DOMAIN].md` has domain-specific context
- **Workflow confusion**: Verify `domain/` structure matches business processes
- **Wrong metrics**: Update success criteria to align with domain objectives

### **Integration Problems**  
- **Cross-project coordination failing**: Test AAI agent access to domain files
- **Learning isolation**: Verify learning system captures cross-project patterns
- **Poor handoff**: Ensure setup instructions enable independent operation

---

## ⏱️ Time Tracking & Optimization

### **Phase Time Targets**
- **Phase 1**: 15 minutes (Planning & Structure)
- **Phase 2**: 30 minutes (Infrastructure Migration) ← *Automation opportunity*
- **Phase 3**: 45 minutes (Domain Specialization) ← *Template opportunity*
- **Phase 4**: 15 minutes (Customization & Integration)
- **Phase 5**: 10 minutes (Validation & Testing)
- **Phase 6**: 5 minutes (Documentation & Handoff)

**Total**: 2 hours | **With automation**: 1 hour target

### **Success Metrics**
- [ ] **Technical Readiness**: 94%+ overall score
- [ ] **Business Validation**: Market opportunity >$10M
- [ ] **Integration Effectiveness**: 92%+ agent coordination
- [ ] **Documentation Quality**: Complete handoff materials

---

## 🏆 Post-Migration Excellence

### **Immediate Actions** (First day)
- [ ] Test all agent functionalities with domain context
- [ ] Validate MCP server responses <2s
- [ ] Confirm learning system capturing domain patterns
- [ ] Execute first `/analyze` command to verify operation

### **Success Confirmation**
- [ ] Domain-specific insights generated accurately
- [ ] Business context integrated in all operations  
- [ ] Cross-project coordination maintained >90%
- [ ] Independent operation capability confirmed

### **Next Development Phase**
- [ ] Begin Phase 1 development priorities
- [ ] Implement domain-specific automation
- [ ] Execute business validation milestones
- [ ] Track success metrics and ROI

---

**🎯 EXPECTED OUTCOME**: Fully operational domain-specific platform with 96% technical readiness, complete AAI intelligence preservation, and validated business opportunity ready for aggressive development.

**🚀 STRATEGIC IMPACT**: Transform AAI from single research engine into multi-domain intelligence ecosystem, achieving market leadership through rapid specialization.**

---

*Checklist derived from WRE Migration (August 6, 2025) - 96% Technical Readiness Achievement*