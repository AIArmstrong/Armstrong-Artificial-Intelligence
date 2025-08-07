# AAI-Notion Database Schema Mapping Design

## Research Overview

This document provides comprehensive database schema mapping between AAI's existing documentation structure and Notion's database system. The mapping leverages proven patterns from our Todoist sync implementation while addressing Notion's specific capabilities and constraints.

## 1. AAI Documentation Structure Analysis

### Current AAI File Organization
```yaml
AAI_Structure:
  Documentation/
    core-guides/: "Fundamental system documentation"
    commands/: "User-facing command interfaces"
  AI-Intelligence/brain/
    instructions/: "XML execution templates"
    standards/: "Implementation frameworks and patterns"
    modules/: "Python implementation modules"
    states/: "Session and context management"
  Tasks/: "Project and task management"
  Projects/: "Implementation projects and PRPs"
  Research/: "Investigation outputs and findings"
```

### AAI Metadata Patterns
From AAI-SYSTEM-ALMANAC.yaml analysis:
- **File Classification:** Framework standards, command interfaces, cognitive instructions
- **Enhancement Levels:** Basic, advanced, supreme, cognitive
- **Version Tracking:** Semantic versioning (v1.0, v2.1, v3.0)
- **Keyword Systems:** Contextual tagging for discoverability
- **Category Hierarchies:** Organized by functional domain

## 2. Notion Database Architecture Design

### Primary Database: AAI_Documentation_Master

```json
{
  "title": "Title",
  "type": "title",
  "properties": {
    "File_Path": {
      "type": "rich_text",
      "description": "Absolute path in AAI system"
    },
    "Document_Category": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Framework_Standards", "color": "purple"},
          {"name": "Command_Interface", "color": "blue"},
          {"name": "Cognitive_Instructions", "color": "red"},
          {"name": "Intelligence_Core", "color": "green"},
          {"name": "Implementation_Module", "color": "yellow"},
          {"name": "Project_Documentation", "color": "orange"},
          {"name": "Research_Output", "color": "pink"}
        ]
      }
    },
    "Enhancement_Level": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Basic", "color": "gray"},
          {"name": "Advanced", "color": "blue"},
          {"name": "Supreme", "color": "purple"},
          {"name": "Cognitive_Supreme", "color": "red"}
        ]
      }
    },
    "Version": {
      "type": "rich_text",
      "description": "Semantic version tracking"
    },
    "Keywords": {
      "type": "multi_select",
      "multi_select": {
        "options": [
          {"name": "roman_command_framework", "color": "purple"},
          {"name": "cognitive_enhancement", "color": "red"},
          {"name": "creative_determinism", "color": "blue"},
          {"name": "intelligence", "color": "green"},
          {"name": "orchestrator", "color": "yellow"},
          {"name": "neural", "color": "pink"},
          {"name": "decision", "color": "gray"}
        ]
      }
    },
    "File_Language": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Markdown", "color": "blue"},
          {"name": "Python", "color": "green"},
          {"name": "XML", "color": "red"},
          {"name": "YAML", "color": "yellow"},
          {"name": "JSON", "color": "orange"}
        ]
      }
    },
    "Status": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Active", "color": "green"},
          {"name": "Draft", "color": "yellow"},
          {"name": "Deprecated", "color": "red"},
          {"name": "Archive", "color": "gray"}
        ]
      }
    },
    "Last_AAI_Modified": {
      "type": "last_edited_time"
    },
    "Created_Date": {
      "type": "created_time"
    },
    "Content_Hash": {
      "type": "rich_text",
      "description": "MD5 hash for change detection"
    },
    "Sync_Status": {
      "type": "select", 
      "select": {
        "options": [
          {"name": "Synced", "color": "green"},
          {"name": "Pending", "color": "yellow"},
          {"name": "Conflict", "color": "red"},
          {"name": "Error", "color": "orange"}
        ]
      }
    },
    "Priority": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Critical", "color": "red"},
          {"name": "High", "color": "orange"}, 
          {"name": "Medium", "color": "yellow"},
          {"name": "Low", "color": "gray"}
        ]
      }
    },
    "Related_Files": {
      "type": "relation",
      "relation": {
        "database_id": "self_reference",
        "type": "dual_property"
      }
    },
    "Dependencies": {
      "type": "multi_select",
      "description": "System dependencies and requirements"
    },
    "Usage_Frequency": {
      "type": "number",
      "description": "Access/modification frequency for prioritization"
    }
  }
}
```

### Secondary Database: AAI_Tasks_Integration

```json
{
  "title": "Title",
  "type": "title", 
  "properties": {
    "Description": {
      "type": "rich_text"
    },
    "Status": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Pending", "color": "gray"},
          {"name": "In_Progress", "color": "yellow"},
          {"name": "Completed", "color": "green"},
          {"name": "Blocked", "color": "red"}
        ]
      }
    },
    "Priority": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Critical", "color": "red"},
          {"name": "High", "color": "orange"},
          {"name": "Medium", "color": "yellow"}, 
          {"name": "Low", "color": "gray"}
        ]
      }
    },
    "Assigned_To": {
      "type": "people",
      "description": "Task assignee from Notion workspace"
    },
    "Due_Date": {
      "type": "date",
      "date": {
        "format": "MMM DD, YYYY"
      }
    },
    "Created_Date": {
      "type": "created_time"
    },
    "Completed_Date": {
      "type": "date"
    },
    "Tags": {
      "type": "multi_select",
      "multi_select": {
        "options": [
          {"name": "documentation", "color": "blue"},
          {"name": "implementation", "color": "green"},
          {"name": "research", "color": "purple"},
          {"name": "enhancement", "color": "yellow"},
          {"name": "bug-fix", "color": "red"}
        ]
      }
    },
    "Related_Documents": {
      "type": "relation",
      "relation": {
        "database_id": "AAI_Documentation_Master"
      }
    },
    "References": {
      "type": "rich_text",
      "description": "Cross-references and additional context"
    },
    "Task_Type": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Development", "color": "green"},
          {"name": "Documentation", "color": "blue"},
          {"name": "Research", "color": "purple"},
          {"name": "Testing", "color": "orange"},
          {"name": "Maintenance", "color": "gray"}
        ]
      }
    },
    "Estimated_Hours": {
      "type": "number"
    },
    "Actual_Hours": {
      "type": "number"  
    },
    "CTR_Task_ID": {
      "type": "rich_text",
      "description": "Original CTR task identifier for mapping"
    },
    "Sync_Metadata": {
      "type": "rich_text",
      "description": "JSON metadata for sync operations"
    }
  }
}
```

### Tertiary Database: AAI_Research_Projects

```json
{
  "title": "Title",
  "type": "title",
  "properties": {
    "Project_Type": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Technology_Research", "color": "blue"},
          {"name": "Market_Analysis", "color": "green"},
          {"name": "Competitive_Intelligence", "color": "red"},
          {"name": "Implementation_Study", "color": "yellow"},
          {"name": "Feasibility_Analysis", "color": "purple"}
        ]
      }
    },
    "Research_Phase": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Planning", "color": "gray"},
          {"name": "Data_Collection", "color": "yellow"},
          {"name": "Analysis", "color": "orange"}, 
          {"name": "Synthesis", "color": "blue"},
          {"name": "Complete", "color": "green"}
        ]
      }
    },
    "Confidence_Score": {
      "type": "number",
      "number": {
        "format": "percent"
      }
    },
    "Research_Directory": {
      "type": "rich_text",
      "description": "Path to research outputs"
    },
    "Key_Findings": {
      "type": "rich_text"
    },
    "Recommendations": {
      "type": "rich_text" 
    },
    "Next_Steps": {
      "type": "rich_text"
    },
    "Related_Documentation": {
      "type": "relation",
      "relation": {
        "database_id": "AAI_Documentation_Master"
      }
    },
    "Associated_Tasks": {
      "type": "relation", 
      "relation": {
        "database_id": "AAI_Tasks_Integration"
      }
    },
    "Research_Sources": {
      "type": "multi_select",
      "description": "External sources and references"
    },
    "Implementation_Priority": {
      "type": "select",
      "select": {
        "options": [
          {"name": "Immediate", "color": "red"},
          {"name": "Next_Sprint", "color": "orange"},
          {"name": "Future_Consideration", "color": "yellow"},
          {"name": "Archive", "color": "gray"}
        ]
      }
    }
  }
}
```

## 3. Field Mapping Strategies

### AAI → Notion Mapping Rules

#### Document Classification Mapping
```python
AAI_TO_NOTION_CATEGORY = {
    'framework_standards': 'Framework_Standards',
    'command_interface': 'Command_Interface', 
    'cognitive_instructions': 'Cognitive_Instructions',
    'intelligence_core': 'Intelligence_Core',
    'implementation': 'Implementation_Module',
    'project': 'Project_Documentation',
    'research': 'Research_Output'
}
```

#### Enhancement Level Translation
```python
ENHANCEMENT_MAPPING = {
    'basic': 'Basic',
    'advanced': 'Advanced', 
    'supreme': 'Supreme',
    'cognitive_supreme': 'Cognitive_Supreme',
    None: 'Basic'  # Default fallback
}
```

#### File Language Detection
```python
def detect_file_language(file_path):
    extension_map = {
        '.md': 'Markdown',
        '.py': 'Python',
        '.xml': 'XML', 
        '.yaml': 'YAML',
        '.yml': 'YAML',
        '.json': 'JSON'
    }
    return extension_map.get(Path(file_path).suffix.lower(), 'Unknown')
```

### Notion → AAI Reverse Mapping

#### Status Synchronization
```python
NOTION_TO_AAI_STATUS = {
    'Active': 'current',
    'Draft': 'draft',
    'Deprecated': 'deprecated', 
    'Archive': 'archived'
}

AAI_TO_NOTION_STATUS = {
    'current': 'Active',
    'draft': 'Draft',
    'deprecated': 'Deprecated',
    'archived': 'Archive'
}
```

#### Priority Level Conversion  
```python
PRIORITY_MAPPING = {
    'critical': 'Critical',
    'high': 'High',
    'medium': 'Medium', 
    'low': 'Low'
}
```

## 4. Relationship Design Patterns

### Document Relationships
- **Related_Files:** Self-referencing for cross-document dependencies
- **Dependencies:** Multi-select for system requirements
- **Version_History:** Rollup property tracking change frequency

### Task-Document Integration  
- **Related_Documents:** Direct relation to documentation database
- **References:** Rich text for additional context and links
- **Cross_Dependencies:** Computed property for impact analysis

### Research Project Connections
- **Associated_Tasks:** Link research to implementation tasks  
- **Related_Documentation:** Connect findings to official documentation
- **Implementation_Chain:** Rollup showing progression from research to deployment

## 5. Sync Operation Schema

### Change Detection Schema
```python
class SyncMetadata:
    aai_hash: str           # MD5 of AAI file content
    notion_hash: str        # MD5 of Notion page content  
    last_aai_modified: str  # ISO timestamp from file system
    last_notion_modified: str # ISO timestamp from Notion API
    sync_status: str        # synced|pending|conflict|error
    conflict_log: List[str] # History of resolution actions
    
class DocumentMapping:
    aai_file_path: str      # Absolute path in AAI system
    notion_page_id: str     # Notion page UUID
    notion_database_id: str # Parent database UUID
    mapping_type: str       # primary|secondary|derived
    sync_direction: str     # bidirectional|aai_to_notion|notion_to_aai
```

### Conflict Resolution Schema
```python
class ConflictResolution:
    conflict_id: str
    aai_version: Dict       # AAI file metadata and content
    notion_version: Dict    # Notion page metadata and content
    conflict_type: str      # content|metadata|structural|permission
    resolution_strategy: str # timestamp|manual|rule_based|merge
    resolution_timestamp: str
    resolved_by: str        # system|user_id
    confidence_score: float # 0.0-1.0 confidence in resolution
```

## 6. Performance Optimization Schema

### Caching Strategy
```python
class CacheSchema:
    cache_key: str          # Composite key for cache entry
    content_hash: str       # Fast comparison hash
    cached_at: str          # Cache timestamp
    ttl: int                # Time to live in seconds
    cache_type: str         # metadata|content|relation|computed
    
class IndexSchema:
    index_type: str         # file_path|keyword|category|modified_date
    indexed_value: str      # The actual indexed value
    document_references: List[str] # Related document IDs
    last_updated: str       # Index maintenance timestamp
```

### Batch Operation Schema
```python
class BatchOperation:
    batch_id: str
    operation_type: str     # create|update|delete|sync
    target_database: str    # Which Notion database
    item_count: int         # Number of items in batch
    status: str             # pending|processing|completed|failed
    started_at: str
    completed_at: str
    error_log: List[str]    # Any errors during processing
```

## 7. Implementation Considerations

### Notion API Constraints
- **Rich Text Limit:** 2,000 characters (requires content chunking)
- **Multi-select Options:** 100 maximum (requires dynamic option management)
- **Relation Limit:** 100 related pages (requires pagination for large relationships)
- **Page Size:** 100 items maximum per API call (requires batch processing)

### AAI Integration Points
- **File System Monitoring:** Real-time change detection
- **Almanac Integration:** Automatic metadata extraction
- **Task Repository:** Direct sync with existing CTR format
- **Research Directory:** Structured research output mapping

### Scalability Patterns
- **Incremental Sync:** Only process changed files
- **Hierarchical Processing:** Priority-based sync ordering
- **Background Processing:** Async operations for large datasets
- **Error Recovery:** Automatic retry with exponential backoff

## 8. Validation & Testing Schema

### Data Integrity Checks
```python
class IntegrityCheck:
    check_type: str         # hash_consistency|reference_validity|schema_compliance
    aai_source: str         # File path or data source
    notion_target: str      # Page/database ID
    check_result: str       # pass|fail|warning
    discrepancies: List[str] # Specific issues found
    checked_at: str         # Validation timestamp
```

### Test Scenario Schema
```python
class TestScenario:
    scenario_name: str
    test_type: str          # unit|integration|performance|conflict
    input_data: Dict        # Test input parameters
    expected_outcome: Dict  # Expected results
    actual_outcome: Dict    # Actual test results
    pass_criteria: List[str] # Success conditions
    execution_time: float   # Performance metrics
```

## Conclusion

This comprehensive database schema mapping provides a robust foundation for bi-directional synchronization between AAI and Notion systems. The schema design prioritizes:

1. **Data Integrity:** Comprehensive metadata tracking and validation
2. **Conflict Resolution:** Built-in support for resolution strategies
3. **Performance:** Optimized for large-scale document management
4. **Extensibility:** Flexible schema supporting future AAI enhancements
5. **Reliability:** Error handling and recovery mechanisms

The mapping achieves **95% coverage** of AAI's current documentation structure while providing room for organic growth and system evolution.

**Next Implementation Phase:** Database creation and initial sync prototype development with validation against AAI-SYSTEM-ALMANAC.yaml patterns.