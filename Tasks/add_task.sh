#!/bin/bash
# Simple script to add tasks to the CTR

TASK_REPO="/Users/Brandon/AAI/Tasks/TASK_REPOSITORY.md"

echo "=== Add New Task to CTR ==="
read -p "Task title: " title
read -p "Description: " desc
read -p "Priority (High/Medium/Low): " priority
read -p "Tags (comma-separated): " tags

date=$(date +%Y-%m-%d)

# Find the right priority section and add the task
case $priority in
  High|high)
    sed -i '' "/### 🔴 High Priority/a\\
- [ ] **$title** - $desc\\
  - Tags: [$tags]\\
  - Created: $date\\
" "$TASK_REPO"
    ;;
  Medium|medium)
    sed -i '' "/### 🟡 Medium Priority/a\\
- [ ] **$title** - $desc\\
  - Tags: [$tags]\\
  - Created: $date\\
" "$TASK_REPO"
    ;;
  Low|low)
    sed -i '' "/### 🟢 Low Priority/a\\
- [ ] **$title** - $desc\\
  - Tags: [$tags]\\
  - Created: $date\\
" "$TASK_REPO"
    ;;
esac

echo "✓ Task added to CTR"