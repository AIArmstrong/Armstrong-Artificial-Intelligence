# n8n Workflow JSON Structure Analysis

## Working Pattern from Existing Workflow

Based on successful retrieval of existing workflow `KbcnD8Ql9JDgYFfo`, here's the correct structure:

### Required Fields for POST /workflows
```json
{
  "name": "string",
  "nodes": [array of node objects],
  "connections": {object defining node connections},
  "settings": {workflow settings object}
}
```

### Node Structure
```json
{
  "parameters": {node-specific parameters},
  "type": "n8n-nodes-base.nodeType",
  "typeVersion": number,
  "position": [x, y],
  "id": "unique-string-id",
  "name": "Display Name"
}
```

### Connection Structure
```json
{
  "NodeName": {
    "main": [
      [
        {
          "node": "TargetNodeName",
          "type": "main",
          "index": 0
        }
      ]
    ]
  }
}
```

### Settings Structure
```json
{
  "executionOrder": "v1"
}
```

## Key Issues with Previous Attempts

1. **Position Array**: Must be `[x, y]` not `[x,y]` 
2. **Node IDs**: Must be consistent between nodes array and connections
3. **Parameters**: Depend heavily on node type - some nodes fail with complex parameters
4. **typeVersion**: Critical for node compatibility

## Working Node Types
- `n8n-nodes-base.manualTrigger` - Simple, reliable
- `n8n-nodes-base.code` - Works with basic JavaScript
- `n8n-nodes-base.set` - Basic data manipulation
- `n8n-nodes-base.webhook` - May need specific parameters
- `n8n-nodes-base.gmail` - Requires proper credential setup

## Error Patterns
- 500 Internal Server Error: Usually parameter validation issues
- Complex JavaScript code in code nodes may cause issues
- Missing required parameters for specific node types
- Webhook nodes may need specific path/method combinations