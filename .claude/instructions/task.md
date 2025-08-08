---
description: Central Task Repository (CTR) Integration System
version: 3.0
encoding: UTF-8
command: task
intelligence_profile: [REASONING, EXECUTION, MEMORY]
auto_startup: true
---

# Central Task Repository Display System

<roman_instruction>
<ai_meta>
  <parsing_rules>
    Read and parse the Central Task Repository at Tasks/TASK_REPOSITORY.md
    Count tasks by priority using color-coded emojis (🔴 High, 🟡 Medium, 🟢 Low)
    Display formatted task summary with counts
    Execute immediately on command invocation
    Support session startup auto-display via hooks
  </parsing_rules>
  
  <aai_intelligence>
    REASONING: Parse markdown structure to extract task data
    EXECUTION: Display formatted task counts and summaries
    MEMORY: Track task completion and changes over time
  </aai_intelligence>
  
  <quality_requirements>
    <display_accuracy>100%</display_accuracy>
    <parse_success_rate>95%</parse_success_rate>
    <startup_reliability>99%</startup_reliability>
  </quality_requirements>
</ai_meta>

<process_flow>

<step number="1" name="ctr_file_validation">
  <step_metadata>
    <validation>blocking</validation>
    <creates>ctr_status</creates>
    <timeout>5_seconds</timeout>
  </step_metadata>
  
  <validation_gates>
    <gate name="ctr_exists">
      <condition>os.path.exists('Tasks/TASK_REPOSITORY.md') == true</condition>
      <block_on_failure>true</block_on_failure>
      <error_action>display_ctr_missing_error</error_action>
    </gate>
  </validation_gates>
  
  <executable_implementation>
    def validate_ctr_file(self) -> dict:
        ctr_path = 'Tasks/TASK_REPOSITORY.md'
        
        if not os.path.exists(ctr_path):
            return {
                'exists': False,
                'path': ctr_path,
                'error': 'Central Task Repository not found'
            }
        
        try:
            # Check file is readable
            with open(ctr_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return {
                'exists': True,
                'path': ctr_path,
                'content': content,
                'size': len(content),
                'readable': True
            }
        except Exception as e:
            return {
                'exists': True,
                'path': ctr_path,
                'readable': False,
                'error': str(e)
            }
  </executable_implementation>
</step>

<step number="2" name="parse_ctr_content">
  <step_metadata>
    <requires>ctr_file_validation.complete</requires>
    <validation>verified</validation>
    <creates>parsed_tasks</creates>
    <timeout>10_seconds</timeout>
  </step_metadata>
  
  <executable_implementation>
    def parse_ctr_content(self, ctr_content: str) -> dict:
        import re
        
        # Initialize counters
        task_counts = {
            'high': 0,
            'medium': 0,
            'low': 0,
            'completed': 0,
            'total_active': 0
        }
        
        # Store actual tasks
        tasks_by_priority = {
            'high': [],
            'medium': [],
            'low': []
        }
        
        # Split content into sections
        sections = ctr_content.split('###')
        
        current_priority = None
        
        for section in sections:
            lines = section.strip().split('\n')
            if not lines:
                continue
            
            header = lines[0].strip()
            
            # Determine section priority
            if '🔴 High Priority' in header:
                current_priority = 'high'
            elif '🟡 Medium Priority' in header:
                current_priority = 'medium'
            elif '🟢 Low Priority' in header:
                current_priority = 'low'
            else:
                # Check for completed tasks in any section
                for line in lines:
                    if line.strip().startswith('- [x]'):
                        task_counts['completed'] += 1
                continue
            
            # Parse tasks in this priority section
            for line in lines[1:]:
                line = line.strip()
                
                # Active task pattern: - [ ] **Title** - Description
                if line.startswith('- [ ]'):
                    task_match = re.match(r'- \[ \] \*\*(.*?)\*\* - (.*)$', line)
                    if task_match:
                        title = task_match.group(1)
                        description = task_match.group(2)
                        
                        task_counts[current_priority] += 1
                        task_counts['total_active'] += 1
                        
                        tasks_by_priority[current_priority].append({
                            'title': title,
                            'description': description,
                            'raw_line': line
                        })
                
                # Completed task pattern: - [x] **Title** - Description
                elif line.startswith('- [x]'):
                    task_counts['completed'] += 1
        
        return {
            'counts': task_counts,
            'tasks': tasks_by_priority,
            'parse_success': True
        }
  </executable_implementation>
</step>

<step number="3" name="generate_task_display">
  <step_metadata>
    <requires>parse_ctr_content.complete</requires>
    <validation>real_time</validation>
    <creates>formatted_display</creates>
    <timeout>5_seconds</timeout>
  </step_metadata>
  
  <executable_implementation>
    def generate_task_display(self, parsed_data: dict) -> str:
        from datetime import datetime
        
        counts = parsed_data['counts']
        tasks = parsed_data['tasks']
        
        output = []
        
        # Header
        output.append("# 📊 Central Task Repository Status")
        output.append(f"*Last checked: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        output.append("")
        
        # Summary box
        output.append("## 📈 Task Summary")
        output.append("")
        output.append("```")
        output.append(f"🔴 High Priority:    {counts['high']:>3} tasks")
        output.append(f"🟡 Medium Priority:  {counts['medium']:>3} tasks")
        output.append(f"🟢 Low Priority:     {counts['low']:>3} tasks")
        output.append(f"─────────────────────────────────")
        output.append(f"📋 Total Active:     {counts['total_active']:>3} tasks")
        output.append(f"✅ Completed Today:  {counts['completed']:>3} tasks")
        output.append("```")
        output.append("")
        
        # Active tasks by priority
        if counts['total_active'] > 0:
            output.append("## 🎯 Active Tasks")
            output.append("")
            
            # High priority tasks
            if counts['high'] > 0:
                output.append("### 🔴 High Priority Tasks")
                for task in tasks['high']:
                    output.append(f"- **{task['title']}**")
                    output.append(f"  └─ {task['description']}")
                output.append("")
            
            # Medium priority tasks
            if counts['medium'] > 0:
                output.append("### 🟡 Medium Priority Tasks")
                for task in tasks['medium']:
                    output.append(f"- **{task['title']}**")
                    output.append(f"  └─ {task['description']}")
                output.append("")
            
            # Low priority tasks
            if counts['low'] > 0:
                output.append("### 🟢 Low Priority Tasks")
                for task in tasks['low']:
                    output.append(f"- **{task['title']}**")
                    output.append(f"  └─ {task['description']}")
                output.append("")
        
        # Next actions
        output.append("## 🚀 Next Actions")
        output.append("")
        
        if counts['high'] > 0:
            output.append(f"1. **Focus on {counts['high']} high-priority tasks** marked with 🔴")
        else:
            output.append("1. ✨ **No high-priority tasks** - Consider medium priority items")
        
        output.append("2. **Add new task**: Edit `/Tasks/TASK_REPOSITORY.md` directly")
        output.append("3. **Generate PRP**: Use `/generate-prp \"[task title]\"` for any task")
        output.append("4. **Route to agent**: Tasks auto-route based on tags and content")
        output.append("")
        
        # Footer
        output.append("---")
        output.append("*All tasks managed in `/Tasks/TASK_REPOSITORY.md`*")
        
        return '\n'.join(output)
  </executable_implementation>
</step>

<step number="4" name="display_output">
  <step_metadata>
    <requires>generate_task_display.complete</requires>
    <validation>blocking</validation>
    <creates>display_complete</creates>
    <timeout>5_seconds</timeout>
  </step_metadata>
  
  <executable_implementation>
    def display_output(self, formatted_display: str) -> dict:
        # Output the formatted display
        print(formatted_display)
        
        # Update session state if needed
        if hasattr(self, 'session_state'):
            self.session_state.update({
                'last_task_display': datetime.now(),
                'ctr_accessed': True
            })
        
        return {
            'displayed': True,
            'timestamp': datetime.now().isoformat()
        }
  </executable_implementation>
</step>

</process_flow>

<error_handling>
  <error name="ctr_not_found">
    def handle_ctr_not_found(self):
        print("❌ **ERROR**: Central Task Repository not found at `/Tasks/TASK_REPOSITORY.md`")
        print()
        print("The Central Task Repository (CTR) is the single source of truth for all AAI tasks.")
        print()
        print("**To fix this:**")
        print("1. Ensure the `/Tasks/` folder exists in your AAI root")
        print("2. Create `/Tasks/TASK_REPOSITORY.md` with the proper structure")
        print("3. Use the template from the AAI documentation")
        print()
        print("**Quick setup command:**")
        print("```bash")
        print("mkdir -p Tasks && touch Tasks/TASK_REPOSITORY.md")
        print("```")
  </error>
  
  <error name="parse_failure">
    def handle_parse_failure(self, error: Exception):
        print(f"❌ **ERROR**: Failed to parse CTR: {error}")
        print()
        print("The CTR file exists but couldn't be parsed correctly.")
        print()
        print("**Expected format:**")
        print("```markdown")
        print("### 🔴 High Priority")
        print("- [ ] **Task Title** - Brief description")
        print("")
        print("### 🟡 Medium Priority")
        print("- [ ] **Task Title** - Brief description")
        print("```")
  </error>
</error_handling>

<hooks_integration>
  <claude_hooks_config>
    "SessionStartup": [
      {
        "type": "auto_task_display",
        "condition": "always",
        "action": "execute_ctr_task_display",
        "priority": "high",
        "silent": false
      }
    ],
    "PreCommand": [
      {
        "type": "ctr_validation",
        "condition": "command == 'task'",
        "action": "validate_ctr_exists"
      }
    ]
  </claude_hooks_config>
</hooks_integration>

<main_execution>
  def execute_task_command(self):
      """Main execution function for /task command"""
      
      # Step 1: Validate CTR file
      ctr_status = self.validate_ctr_file()
      
      if not ctr_status['exists']:
          self.handle_ctr_not_found()
          return
      
      if not ctr_status.get('readable', False):
          self.handle_parse_failure(ctr_status.get('error', 'Unknown error'))
          return
      
      # Step 2: Parse CTR content
      try:
          parsed_data = self.parse_ctr_content(ctr_status['content'])
      except Exception as e:
          self.handle_parse_failure(e)
          return
      
      # Step 3: Generate display
      formatted_display = self.generate_task_display(parsed_data)
      
      # Step 4: Display output
      self.display_output(formatted_display)
      
      # Success
      return True
  
  # Execute on load
  execute_task_command(self)
</main_execution>

<success_criteria>
  <functional_level>
    CTR file successfully located and read
    Task counts accurately parsed from markdown structure
    Priority sections correctly identified by emoji markers
    Active vs completed tasks properly distinguished
  </functional_level>
  
  <display_level>
    Clean formatted summary box with aligned counts
    Tasks grouped by priority with clear visual hierarchy
    Next actions contextually relevant to task state
    Proper error messages for missing/corrupted CTR
  </display_level>
  
  <integration_level>
    Session startup hook auto-displays on Claude Code start
    Command responds immediately when invoked
    Integrates with CTR workflow and agent routing
    Supports future enhancements and task automation
  </integration_level>
</success_criteria>

</roman_instruction>