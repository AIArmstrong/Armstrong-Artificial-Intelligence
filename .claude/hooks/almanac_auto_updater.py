#!/usr/bin/env python3
"""
AAI System Almanac Auto-Updater Hook
Automatically updates AAI-SYSTEM-ALMANAC.yaml when new files are created
"""

import os
import sys
import json
import yaml
from pathlib import Path
from datetime import datetime
import ast
import mimetypes

class AlmanacAutoUpdater:
    def __init__(self):
        # Detect if running in WSL and adjust paths accordingly
        if os.path.exists("/mnt/c/Users/Brandon/AAI"):
            self.aai_root = Path("/mnt/c/Users/Brandon/AAI")
        else:
            self.aai_root = Path("C:/Users/Brandon/AAI")
        self.almanac_path = self.aai_root / "Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml"
        self.ignore_patterns = {
            '.git', '__pycache__', '.pyc', '.tmp', '.log', 
            'node_modules', '.venv', 'venv', '.env'
        }
        
    def should_ignore_file(self, file_path):
        """Check if file should be ignored based on patterns"""
        path_str = str(file_path)
        return any(pattern in path_str for pattern in self.ignore_patterns)
    
    def analyze_python_file(self, file_path):
        """Extract metadata from Python files using AST"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            tree = ast.parse(content)
            
            # Extract docstring
            docstring = ast.get_docstring(tree)
            description = docstring.split('\n')[0] if docstring else f"Python module at {file_path.name}"
            
            # Extract imports for keywords
            imports = []
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.extend([alias.name for alias in node.names])
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imports.append(node.module)
            
            # Extract classes and functions
            classes = [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
            functions = [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
            
            keywords = list(set(imports[:5] + classes[:3] + functions[:3] + ["python"]))
            
            return {
                'description': description[:200],  # Limit description length
                'keywords': keywords[:10],  # Limit keywords
            }
        except Exception as e:
            return {
                'description': f"Python module at {file_path.name}",
                'keywords': ["python"]
            }
    
    def analyze_markdown_file(self, file_path):
        """Extract metadata from Markdown files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            lines = content.split('\n')
            title = next((line.lstrip('# ') for line in lines if line.startswith('#')), file_path.stem)
            
            # Extract keywords from headers and content
            headers = [line.lstrip('# ').lower() for line in lines if line.startswith('#')]
            keywords = ["markdown", "documentation"] + headers[:5]
            
            return {
                'description': title[:200],
                'keywords': list(set(keywords[:10]))
            }
        except Exception:
            return {
                'description': f"Markdown documentation: {file_path.stem}",
                'keywords': ["markdown", "documentation"]
            }
    
    def analyze_json_file(self, file_path):
        """Extract metadata from JSON files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Try to determine purpose from structure
            if isinstance(data, dict):
                top_keys = list(data.keys())[:5]
                keywords = ["json", "configuration"] + [k.lower() for k in top_keys]
            else:
                keywords = ["json", "data"]
            
            return {
                'description': f"JSON configuration/data file: {file_path.name}",
                'keywords': keywords[:10]
            }
        except Exception:
            return {
                'description': f"JSON file: {file_path.name}",
                'keywords': ["json"]
            }
    
    def categorize_file(self, file_path):
        """Determine file category based on path and type"""
        path_parts = file_path.parts
        
        # Category mapping based on directory structure
        if "AI-Intelligence" in path_parts:
            if "brain" in path_parts:
                return "ai_intelligence_brain"
            elif "agents" in path_parts:
                return "ai_intelligence_agents"
            else:
                return "ai_intelligence_core"
        elif "ottomator-agents" in path_parts:
            return "ottomator_agents"
        elif "Documentation" in path_parts:
            return "documentation"
        elif "Projects" in path_parts:
            return "projects"
        elif "Research" in path_parts:
            return "research"
        elif "Infrastructure" in path_parts:
            return "infrastructure"
        elif "Integrations" in path_parts:
            return "integrations"
        elif "Tasks" in path_parts:
            return "tasks"
        elif "Archive" in path_parts:
            return "archive"
        elif ".claude" in path_parts:
            return "claude_system"
        else:
            return "miscellaneous"
    
    def analyze_file(self, file_path):
        """Analyze any file and extract metadata"""
        file_path = Path(file_path)
        
        if self.should_ignore_file(file_path):
            return None
        
        # Determine file language/type
        suffix = file_path.suffix.lower()
        mime_type, _ = mimetypes.guess_type(str(file_path))
        
        if suffix == '.py':
            file_language = "python"
            analysis = self.analyze_python_file(file_path)
        elif suffix in ['.md', '.markdown']:
            file_language = "markdown"
            analysis = self.analyze_markdown_file(file_path)
        elif suffix == '.json':
            file_language = "json"
            analysis = self.analyze_json_file(file_path)
        elif suffix in ['.yml', '.yaml']:
            file_language = "yaml"
            analysis = {'description': f"YAML configuration: {file_path.name}", 'keywords': ["yaml", "configuration"]}
        elif suffix in ['.js', '.jsx']:
            file_language = "javascript"
            analysis = {'description': f"JavaScript file: {file_path.name}", 'keywords': ["javascript"]}
        elif suffix in ['.ts', '.tsx']:
            file_language = "typescript" 
            analysis = {'description': f"TypeScript file: {file_path.name}", 'keywords': ["typescript"]}
        elif suffix in ['.sh', '.bash']:
            file_language = "shell"
            analysis = {'description': f"Shell script: {file_path.name}", 'keywords': ["shell", "script"]}
        elif suffix in ['.ps1']:
            file_language = "powershell"
            analysis = {'description': f"PowerShell script: {file_path.name}", 'keywords': ["powershell", "script"]}
        elif suffix in ['.sql']:
            file_language = "sql"
            analysis = {'description': f"SQL file: {file_path.name}", 'keywords': ["sql", "database"]}
        else:
            file_language = "text"
            analysis = {'description': f"File: {file_path.name}", 'keywords': ["text"]}
        
        # Get file size and modification time
        try:
            stat_info = file_path.stat()
            size_kb = round(stat_info.st_size / 1024, 1)
            last_modified = datetime.fromtimestamp(stat_info.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
        except:
            size_kb = 0
            last_modified = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Calculate complexity score (basic heuristic)
        complexity_score = min(10, max(1, int(size_kb / 5) + len(analysis.get('keywords', []))))
        
        return {
            'name': file_path.name,
            'description': analysis['description'],
            'file_language': file_language,
            'keywords': analysis['keywords'],
            'category': self.categorize_file(file_path),
            'complexity_score': complexity_score,
            'size_kb': size_kb,
            'last_modified': last_modified
        }
    
    def load_almanac(self):
        """Load existing almanac or create new structure"""
        if self.almanac_path.exists():
            with open(self.almanac_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        else:
            return {
                'version': '2.0',
                'last_updated': datetime.now().strftime('%Y-%m-%d'),
                'system_metadata': {
                    'total_files_analyzed': 0,
                    'auto_update_enabled': True
                },
                'files': {}
            }
    
    def save_almanac(self, almanac_data):
        """Save almanac back to YAML file"""
        almanac_data['last_updated'] = datetime.now().strftime('%Y-%m-%d')
        
        # Update system metadata while preserving existing structure
        if 'system_metadata' not in almanac_data:
            almanac_data['system_metadata'] = {}
        
        # Preserve existing metadata but update file count
        almanac_data['system_metadata']['total_files_analyzed'] = len(almanac_data['files'])
        
        # Ensure auto_update_enabled is set
        if 'auto_update_enabled' not in almanac_data['system_metadata']:
            almanac_data['system_metadata']['auto_update_enabled'] = True
        
        # Ensure directory exists
        self.almanac_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(self.almanac_path, 'w', encoding='utf-8') as f:
            yaml.dump(almanac_data, f, default_flow_style=False, sort_keys=False, width=120)
    
    def update_almanac_with_new_file(self, new_file_path):
        """Add new file to almanac"""
        file_analysis = self.analyze_file(new_file_path)
        if not file_analysis:
            return False
        
        almanac = self.load_almanac()
        
        # Convert to relative path from AAI root
        try:
            relative_path = str(Path(new_file_path).relative_to(self.aai_root))
        except ValueError:
            relative_path = str(new_file_path)
        
        # Add to almanac
        almanac['files'][relative_path] = file_analysis
        
        # Save updated almanac
        self.save_almanac(almanac)
        
        print(f"[SUCCESS] Added to almanac: {relative_path}")
        return True

def main():
    """Hook entry point - called from PostToolUse hooks"""
    new_file_path = None
    
    # Method 1: Try to read JSON from stdin (Claude hook format)
    try:
        if not sys.stdin.isatty():  # Check if there's input
            input_data = json.load(sys.stdin)
            tool_input = input_data.get("tool_input", {})
            new_file_path = tool_input.get("file_path", "")
    except (json.JSONDecodeError, Exception):
        pass  # Continue to other methods
    
    # Method 2: Try command line arguments
    if not new_file_path and len(sys.argv) >= 2:
        new_file_path = sys.argv[1]
    
    # Method 3: Scan for recent modifications (fallback)
    if not new_file_path:
        updater = AlmanacAutoUpdater()
        recent_files = []
        
        # Look for recently modified files in the last 60 seconds
        for root, dirs, files in os.walk(updater.aai_root):
            # Skip ignored directories
            dirs[:] = [d for d in dirs if not updater.should_ignore_file(Path(root) / d)]
            
            for file in files:
                file_path = Path(root) / file
                if not updater.should_ignore_file(file_path):
                    try:
                        mtime = file_path.stat().st_mtime
                        if datetime.now().timestamp() - mtime < 60:  # Modified in last 60 seconds
                            recent_files.append(str(file_path))
                    except:
                        continue
        
        # Process all recent files
        if recent_files:
            for file_path in recent_files:
                if os.path.exists(file_path):
                    success = updater.update_almanac_with_new_file(file_path)
                    if success:
                        print(f"Almanac updated with: {file_path}")
            sys.exit(0)
        else:
            print("No recent files found to update almanac", file=sys.stderr)
            sys.exit(0)
    
    # Process the specified file
    if new_file_path and os.path.exists(new_file_path):
        updater = AlmanacAutoUpdater()
        success = updater.update_almanac_with_new_file(new_file_path)
        
        if success:
            print(f"Almanac updated with: {new_file_path}")
    
    sys.exit(0)

if __name__ == "__main__":
    main()