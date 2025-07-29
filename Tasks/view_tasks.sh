#!/bin/bash
# Simple task viewer for CTR

TASK_REPO="Tasks/TASK_REPOSITORY.md"

echo "=== Central Task Repository ==="
echo

# Count active tasks
active_high=$(grep -A 100 "### 🔴 High Priority" "$TASK_REPO" | grep -B 100 "### 🟡 Medium Priority" | grep "\- \[ \]" | wc -l)
active_med=$(grep -A 100 "### 🟡 Medium Priority" "$TASK_REPO" | grep -B 100 "### 🟢 Low Priority" | grep "\- \[ \]" | wc -l)
active_low=$(grep -A 100 "### 🟢 Low Priority" "$TASK_REPO" | grep -B 100 "^---" | grep "\- \[ \]" | wc -l)
completed=$(grep "\- \[x\]" "$TASK_REPO" | wc -l)

echo "📊 Task Summary:"
echo "  🔴 High Priority: $active_high"
echo "  🟡 Medium Priority: $active_med"
echo "  🟢 Low Priority: $active_low"
echo "  Completed: $completed"
echo

echo "📋 Active Tasks:"
grep -A 3 "\- \[ \]" "$TASK_REPO" | sed 's/^/  /'

echo
echo "View full details: cat $TASK_REPO"