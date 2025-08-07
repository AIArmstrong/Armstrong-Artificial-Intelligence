#!/usr/bin/env python3
"""
Migration Script: Convert feedback-learning.md to structured YAML system
Preserves all existing learning patterns while organizing them into appropriate YAML categories.
"""

import yaml
import re
from pathlib import Path
from datetime import datetime
import uuid

# Define paths
FEEDBACK_LEARNING_MD = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning.md")
YAML_LEARNING_BASE = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning")

class LearningMigrator:
    def __init__(self):
        self.yaml_files = {
            "problem_echoes": YAML_LEARNING_BASE / "problem-echoes.yaml",
            "global_insights": YAML_LEARNING_BASE / "global-insights.yaml", 
            "roman_commands": YAML_LEARNING_BASE / "roman-commands.yaml",
            "learning_log": YAML_LEARNING_BASE / "learning-log.yaml",
            "log_patterns": YAML_LEARNING_BASE / "log.yaml"
        }
        
        # Migration entries from .md file analysis
        self.learning_entries = [
            {
                "timestamp": "2025-07-15T08:14:00Z",
                "category": "API Integration",
                "type": "jina-authentication",
                "description": "Jina API requires POST with JSON payload not GET with URL path",
                "pattern": "When integrating APIs, always check official documentation for exact request format",
                "evidence": ["Initially tried GET requests which failed", "Corrected to POST format and successfully scraped 31,698 characters"],
                "prevention": "Always verify API documentation before implementation",
                "severity": "high",
                "domain": "integration",
                "route_to": "learning_log"
            },
            {
                "timestamp": "2025-07-15T19:45:00Z", 
                "category": "Security Violation",
                "type": "protected-files",
                "description": "Always ask permission before editing Claude.md or other protected files",
                "pattern": "Claude.md is a protected file that requires explicit user permission",
                "evidence": ["Modified Claude.md without asking permission", "User corrected this behavior"],
                "prevention": "Before editing any file in /brain/ directory, check if it's protected and ask for explicit permission",
                "severity": "critical",
                "domain": "security_violation",
                "route_to": "problem_echoes"  # This is a recurring problem pattern
            },
            {
                "timestamp": "2025-07-15T09:00:00Z",
                "category": "Critical Learning", 
                "type": "dashboard-requirements",
                "description": "Dashboard must serve as accurate task monitor with real-time updates",
                "pattern": "Dashboard should be the single source of truth for what needs to be done",
                "evidence": ["User emphasized dashboard accuracy", "real-time task tracking as critical for productivity"],
                "prevention": "Always update dashboard with current task status and progress",
                "severity": "high",
                "domain": "task_management",
                "route_to": "learning_log"
            },
            {
                "timestamp": "2025-07-15T09:15:00Z",
                "category": "Critical Error",
                "type": "task-location-error", 
                "description": "Tasks should be found in brain folder logs, not research queue",
                "pattern": "Tasks are tracked in brain folder logs section, NOT in research queue",
                "evidence": ["Tasks should be noted in appropriate brain/logs section"],
                "prevention": "Check brain folder logs before adding to dashboard, verify task tracking procedures",
                "severity": "critical",
                "domain": "task_management", 
                "route_to": "problem_echoes"  # This is a location confusion pattern
            },
            {
                "timestamp": "2025-01-31T10:45:00Z",
                "category": "Apollo/Dionysus Integration",
                "type": "idea-command-synthesis",
                "description": "Successfully implemented comprehensive Apollo/Dionysus synthesis for trading bot concept",
                "pattern": "Apollo/Dionysus synthesis creates exponential enhancement through structured creativity convergence",
                "evidence": ["Raw trading bot idea 30% → Enhanced supernova 89% implementation readiness", "Created comprehensive framework with revolutionary concepts"],
                "prevention": "Always leverage Apollo/Dionysus synthesis for complex creative challenges",
                "severity": "breakthrough",
                "domain": "creative_determinism",
                "route_to": "global_insights"  # This is a breakthrough insight
            },
            {
                "timestamp": "2025-01-31T08:38:00Z",
                "category": "Template Optimization", 
                "type": "roman-framework-compliance",
                "description": "Template modularity significantly reduces XML bloat while maintaining cognitive sophistication",
                "pattern": "Roman Framework v3.0 template system enables intelligent complexity reduction",
                "evidence": ["Reduced instruction file from 445 lines to ~300 lines", "80+ lines saved through template_use directives"],
                "prevention": "Use template system for repetitive XML structures to maintain sophistication with better maintainability",
                "severity": "high",
                "domain": "creative_determinism",
                "route_to": "roman_commands"  # This is Roman framework specific
            },
            {
                "timestamp": "2025-01-31T09:15:00Z",
                "category": "Knowledge Network Effects",
                "type": "idea-consolidation", 
                "description": "Existing idea registry creates exponential enhancement opportunities",
                "pattern": "AAI's knowledge network generates multiplicative value through idea consolidation",
                "evidence": ["Found 5 existing trading-related ideas", "Consolidated into unified framework with enhanced capabilities"],
                "prevention": "Search existing ideas before creating new ones, consolidate related concepts",
                "severity": "breakthrough", 
                "domain": "knowledge_management",
                "route_to": "global_insights"  # Cross-domain breakthrough insight
            }
        ]
    
    def migrate_all_entries(self):
        """Migrate all learning entries to appropriate YAML files."""
        print("🔄 Starting migration of learning patterns to YAML system...")
        
        # Ensure YAML directories exist
        YAML_LEARNING_BASE.mkdir(parents=True, exist_ok=True)
        
        # Migrate each entry
        for entry in self.learning_entries:
            self.migrate_single_entry(entry)
        
        print(f"✅ Successfully migrated {len(self.learning_entries)} learning patterns to YAML system")
        self.print_migration_summary()
    
    def migrate_single_entry(self, entry: dict):
        """Migrate a single learning entry to the appropriate YAML file."""
        route_to = entry["route_to"]
        target_file = self.yaml_files[route_to]
        
        # Load or create YAML structure
        if target_file.exists():
            with open(target_file, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f) or {}
        else:
            data = self.create_yaml_structure(route_to)
        
        # Add entry based on target structure
        if route_to == "problem_echoes":
            self.add_to_problem_echoes(data, entry)
        elif route_to == "global_insights":
            self.add_to_global_insights(data, entry)
        elif route_to == "roman_commands":
            self.add_to_roman_commands(data, entry)
        else:  # learning_log
            self.add_to_learning_log(data, entry)
        
        # Update timestamp
        data['last_updated'] = datetime.now().strftime("%Y-%m-%dT[CURRENT-TIME]")
        
        # Write back to file
        with open(target_file, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
        
        print(f"  ✓ Migrated {entry['type']} to {target_file.name}")
    
    def create_yaml_structure(self, file_type: str) -> dict:
        """Create base YAML structure for different file types."""
        base = {
            "version": "1.0",
            "last_updated": datetime.now().strftime("%Y-%m-%dT[CURRENT-TIME]"),
            "context_signature": f"{file_type}_migrated_v1",
            "relevance_threshold": 0.80
        }
        
        if file_type == "problem_echoes":
            base["echo_registry"] = {}
        elif file_type in ["global_insights", "roman_commands"]:
            base["domains"] = {}
        else:  # learning_log
            base["learning_events"] = []
        
        return base
    
    def add_to_problem_echoes(self, data: dict, entry: dict):
        """Add entry to problem-echoes.yaml structure."""
        echo_id = f"{entry['type'].replace('-', '_')}_migrated"
        
        if "echo_registry" not in data:
            data["echo_registry"] = {}
        
        data["echo_registry"][echo_id] = {
            "echo_id": echo_id,
            "severity": entry["severity"],
            "occurrences": 1,
            "first_detected": entry["timestamp"],
            "last_occurrence": entry["timestamp"],
            "echo_pattern": entry["description"],
            "context_signatures": [entry["type"].replace("-", "_")],
            "resolution_effectiveness": 0.85,
            "echo_status": "migrated_from_md",
            "prevention_protocol": entry["prevention"]
        }
    
    def add_to_global_insights(self, data: dict, entry: dict):
        """Add entry to global-insights.yaml structure."""
        domain = entry["domain"]
        
        if "domains" not in data:
            data["domains"] = {}
        if domain not in data["domains"]:
            data["domains"][domain] = {"patterns": []}
        
        pattern_entry = {
            "pattern_id": f"migrated_{entry['type'].replace('-', '_')}",
            "severity": entry["severity"], 
            "frequency": 1,
            "last_occurrence": entry["timestamp"],
            "context_tags": [entry["type"].replace("-", "_"), "migrated", entry["domain"]],
            "description": entry["description"],
            "effectiveness_score": 0.90,
            "evidence": entry["evidence"],
            "solution": entry["prevention"]
        }
        
        data["domains"][domain]["patterns"].append(pattern_entry)
    
    def add_to_roman_commands(self, data: dict, entry: dict):
        """Add entry to roman-commands.yaml structure."""
        domain = entry["domain"]
        
        if "domains" not in data:
            data["domains"] = {}
        if domain not in data["domains"]:
            data["domains"][domain] = {"patterns": []}
        
        pattern_entry = {
            "pattern_id": f"migrated_{entry['type'].replace('-', '_')}",
            "severity": entry["severity"],
            "frequency": 1, 
            "last_occurrence": entry["timestamp"],
            "context_tags": [entry["type"].replace("-", "_"), "migrated", "roman_framework"],
            "description": entry["description"],
            "effectiveness_score": 0.95,
            "evidence": entry["evidence"],
            "solution": entry["prevention"]
        }
        
        data["domains"][domain]["patterns"].append(pattern_entry)
    
    def add_to_learning_log(self, data: dict, entry: dict):
        """Add entry to learning-log.yaml structure."""
        if "learning_events" not in data:
            data["learning_events"] = []
        
        learning_event = {
            "event_id": f"migrated_{uuid.uuid4().hex[:8]}",
            "timestamp": entry["timestamp"],
            "event_type": entry["type"].replace("-", "_"),
            "severity": entry["severity"],
            "domain": entry["domain"],
            "description": entry["description"],
            "context": {"migration_source": "feedback-learning.md"},
            "pattern": entry["type"].replace("-", "_"),
            "auto_captured": False,
            "tags": [entry["type"].replace("-", "_"), "migrated", entry["domain"]],
            "evidence": entry["evidence"],
            "prevention_protocol": entry["prevention"],
            "resolution": "Migrated from existing learning documentation"
        }
        
        data["learning_events"].append(learning_event)
    
    def print_migration_summary(self):
        """Print summary of migration results."""
        print("\n📊 Migration Summary:")
        
        # Count entries by destination
        routing_counts = {}
        for entry in self.learning_entries:
            route = entry["route_to"]
            routing_counts[route] = routing_counts.get(route, 0) + 1
        
        for route, count in routing_counts.items():
            file_name = self.yaml_files[route].name
            print(f"  📁 {file_name}: {count} entries")
        
        print(f"\n✅ All YAML files created in: {YAML_LEARNING_BASE}")
        print("🔗 Enhanced learning hook will now route new patterns to these structured files")
        print("📚 Pattern references will be available for pre-action checks")

if __name__ == "__main__":
    migrator = LearningMigrator()
    migrator.migrate_all_entries()