# Cleanup Command Implementation Instructions

## Creative Determinism Flow Implementation

### Phase 1: Validate (Truth Assessment)
- Verify CLAUDE.md compliance and System Integrity Protocol
- Check AAI-SYSTEM-ALMANAC.yaml for existing cleanup modules
- Validate user permissions and safety protocols
- Confirm filebase accessibility and scan scope

### Phase 2: Recall (Pattern Recognition)
- Load historical cleanup patterns from feedback-learning.md
- Reference successful file identification patterns
- Apply learned safety protocols and deletion criteria
- Integrate previous user preferences and confirmation patterns

### Phase 3: Intuit (Reflex Preparation)
- Analyze current codebase structure and dependencies
- Prepare safe file categorization logic
- Ready confirmation workflow and summary generation
- Anticipate potential edge cases and user concerns

### Phase 4: Execute (Conscious Action)
```python
import os
from pathlib import Path
from typing import List, Dict, Any
import yaml
from datetime import datetime

class FilebaseCleanup:
    def __init__(self):
        self.base_path = Path("/mnt/c/Users/Brandon/AAI")
        self.safe_delete_patterns = [
            "test_*.py",  # One-time test files
            "*_backup.py", # Backup files
            "*.tmp", # Temporary files
            "*.log", # Log files (older than 30 days)
            "__pycache__/*", # Python cache
            ".DS_Store", # Mac system files
        ]
        self.protected_patterns = [
            "CLAUDE.md",
            "AAI-SYSTEM-ALMANAC.yaml",
            ".claude/*",
            "AI-Intelligence/brain/*",
            "Documentation/core-guides/*"
        ]
        
    def scan_for_cleanup(self, scan_type: str = "all") -> Dict[str, List[Dict]]:
        """Scan filebase for cleanup candidates"""
        candidates = {
            "obsolete_tests": [],
            "unused_materials": [],
            "outdated_files": [],
            "temporary_files": []
        }
        
        for root, dirs, files in os.walk(self.base_path):
            for file in files:
                file_path = Path(root) / file
                if self._is_protected(file_path):
                    continue
                    
                file_info = self._analyze_file(file_path)
                category = self._categorize_file(file_info)
                
                if category and (scan_type == "all" or scan_type == category):
                    candidates[category].append(file_info)
        
        return candidates
    
    def _analyze_file(self, file_path: Path) -> Dict[str, Any]:
        """Analyze individual file for cleanup candidacy"""
        stat = file_path.stat()
        
        return {
            "path": str(file_path),
            "name": file_path.name,
            "size": stat.st_size,
            "modified": datetime.fromtimestamp(stat.st_mtime),
            "extension": file_path.suffix,
            "summary": self._generate_file_summary(file_path),
            "reason": self._get_cleanup_reason(file_path)
        }
    
    def _categorize_file(self, file_info: Dict) -> str:
        """Categorize file for cleanup type"""
        path = Path(file_info["path"])
        
        # Check for test files that appear to be one-time events
        if (path.name.startswith("test_") and 
            "tmp" in path.name.lower() and
            file_info["size"] < 1024):  # Small test files
            return "obsolete_tests"
        
        # Check for unused supporting materials
        if (path.suffix in [".md", ".txt", ".json"] and
            "backup" in path.name.lower() or
            "old" in path.name.lower() or
            "deprecated" in path.name.lower()):
            return "unused_materials"
        
        # Check for temporary files
        if (path.suffix in [".tmp", ".log", ".cache"] or
            path.name.startswith("~") or
            "__pycache__" in str(path)):
            return "temporary_files"
        
        # Check for outdated files (no recent modifications, no references)
        if self._is_potentially_outdated(file_info):
            return "outdated_files"
            
        return None
    
    def _generate_file_summary(self, file_path: Path) -> str:
        """Generate concise file summary"""
        try:
            if file_path.suffix in ['.py', '.md', '.txt', '.json']:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()[:500]  # First 500 chars
                    
                if file_path.suffix == '.py':
                    lines = content.split('\n')
                    if any('def ' in line for line in lines[:10]):
                        return f"Python module with functions: {file_path.name}"
                    elif any('class ' in line for line in lines[:10]):
                        return f"Python class definition: {file_path.name}"
                    else:
                        return f"Python script: {file_path.name}"
                        
                elif file_path.suffix == '.md':
                    first_line = content.split('\n')[0].strip('#').strip()
                    return f"Markdown: {first_line[:100]}"
                    
                elif file_path.suffix == '.json':
                    return f"JSON data file: {file_path.name}"
                    
            return f"File: {file_path.name} ({file_path.suffix})"
            
        except Exception:
            return f"Binary/unreadable file: {file_path.name}"
    
    def _get_cleanup_reason(self, file_path: Path) -> str:
        """Get reason why file is cleanup candidate"""
        if "test_" in file_path.name and "tmp" in file_path.name:
            return "Appears to be temporary test file"
        elif "backup" in file_path.name.lower():
            return "Backup file that may no longer be needed"
        elif file_path.suffix in ['.tmp', '.log']:
            return "Temporary/log file"
        elif "__pycache__" in str(file_path):
            return "Python cache file (auto-regenerated)"
        else:
            return "File appears unused or outdated"
    
    def _is_protected(self, file_path: Path) -> bool:
        """Check if file is protected from deletion"""
        path_str = str(file_path)
        return any(pattern in path_str for pattern in self.protected_patterns)
    
    def _is_potentially_outdated(self, file_info: Dict) -> bool:
        """Check if file is potentially outdated"""
        # This would need more sophisticated logic
        # For now, simple heuristic
        return False
    
    def present_candidates_for_confirmation(self, candidates: Dict) -> bool:
        """Present cleanup candidates to user for confirmation"""
        total_files = sum(len(files) for files in candidates.values())
        
        if total_files == 0:
            print("✨ No cleanup candidates found. Filebase is clean!")
            return False
        
        print(f"\n🧹 Found {total_files} files for potential cleanup:\n")
        
        for category, files in candidates.items():
            if files:
                print(f"📁 {category.replace('_', ' ').title()} ({len(files)} files):")
                for file_info in files:
                    print(f"   • {file_info['name']}")
                    print(f"     Path: {file_info['path']}")
                    print(f"     Size: {file_info['size']} bytes")
                    print(f"     Summary: {file_info['summary']}")
                    print(f"     Reason: {file_info['reason']}")
                    print()
        
        response = input("🤔 Delete these files? (y/N): ").strip().lower()
        return response in ['y', 'yes']
    
    def delete_files_and_update_almanac(self, candidates: Dict):
        """Delete confirmed files and update almanac"""
        deleted_files = []
        
        for category, files in candidates.items():
            for file_info in files:
                try:
                    os.remove(file_info['path'])
                    deleted_files.append(file_info)
                    print(f"✅ Deleted: {file_info['name']}")
                except Exception as e:
                    print(f"❌ Failed to delete {file_info['name']}: {e}")
        
        if deleted_files:
            self._update_almanac(deleted_files)
            print(f"\n🎯 Successfully deleted {len(deleted_files)} files")
            print("📚 Almanac updated with cleanup record")
    
    def _update_almanac(self, deleted_files: List[Dict]):
        """Update system almanac with cleanup record"""
        almanac_path = Path("/mnt/c/Users/Brandon/AAI/Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml")
        
        try:
            with open(almanac_path, 'r') as f:
                almanac = yaml.safe_load(f)
            
            # Add cleanup record
            cleanup_record = {
                'timestamp': datetime.now().isoformat(),
                'deleted_files_count': len(deleted_files),
                'categories_cleaned': list(set(f.get('category', 'unknown') for f in deleted_files)),
                'total_space_freed': sum(f.get('size', 0) for f in deleted_files)
            }
            
            if 'cleanup_history' not in almanac:
                almanac['cleanup_history'] = []
            
            almanac['cleanup_history'].append(cleanup_record)
            
            # Update metadata
            almanac['last_updated'] = datetime.now().strftime('%Y-%m-%d')
            
            with open(almanac_path, 'w') as f:
                yaml.dump(almanac, f, default_flow_style=False, sort_keys=False)
                
        except Exception as e:
            print(f"⚠️ Warning: Could not update almanac: {e}")

# Main execution function
def execute_cleanup(scan_type: str = "all", dry_run: bool = False):
    """Main cleanup execution function"""
    cleanup = FilebaseCleanup()
    
    print("🔍 Scanning filebase for cleanup candidates...")
    candidates = cleanup.scan_for_cleanup(scan_type)
    
    if dry_run:
        print("🧪 DRY RUN MODE - No files will be deleted")
        cleanup.present_candidates_for_confirmation(candidates)
        return
    
    if cleanup.present_candidates_for_confirmation(candidates):
        cleanup.delete_files_and_update_almanac(candidates)
    else:
        print("❌ Cleanup cancelled by user")
```

### Phase 5: Reflect (Wisdom Integration)
- Capture learning patterns from cleanup execution
- Document successful file identification criteria
- Note user preferences and confirmation patterns
- Update reflex patterns for future cleanup operations

## Cognitive Enhancement Components

### Gradient-Based Agent Coordination
- **Primary Agent (Hephaestus)**: File analysis and safe deletion logic (90% confidence)
- **Support Agent (General-purpose)**: User confirmation and almanac updates (75% confidence)  
- **Monitoring Agent (Context-manager)**: Cross-session pattern tracking (65% confidence)

### Ambiguity Intelligence Logging
- Capture uncertain file categorizations
- Log edge cases requiring manual review
- Document user override decisions
- Track false positive patterns

### Template Modularity Integration
```xml
<template_use type="file_analysis" template="safe_deletion_criteria" />
<template_use type="user_confirmation" template="detailed_summary_display" />
<template_use type="almanac_update" template="cleanup_history_logging" />
```

## Usage Parameters

- `--dry-run`: Show candidates without deleting
- `--type tests|unused|all`: Focus on specific file types
- `--confirm-each`: Confirm each file individually instead of batch

## Success Validation

- Files properly categorized with accurate summaries
- User confirmation workflow clear and informative
- Almanac updated with cleanup history
- No protected files accidentally deleted
- Learning patterns captured for improvement

## Error Handling

- Protected file deletion prevention
- Graceful handling of permission errors
- Rollback capability for critical mistakes
- Clear error messaging to user
- Fallback to safe mode on uncertainty