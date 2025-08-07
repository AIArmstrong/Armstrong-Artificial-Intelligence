# Excalidraw Bidirectional Sync - Implementation Plan

## Phase 1: Schema Validation Fixes ✅ COMPLETED

**Issue Fixed**: Type coercion for fontFamily field and sensible defaults
**Changes Made**:
- Added `z.union([z.string(), z.number()]).transform(String)` for fontFamily
- Added default values for width, height, strokeColor, etc.
- Applied to both CreateElementSchema and UpdateElementSchema

**Expected Impact**: Eliminates "Expected string, received number" errors

## Phase 2: Bidirectional Sync Architecture (IN PROGRESS)

### Current Architecture Gap Identified:
```
MCP Server (index.js)     Express Server (server.js)
┌─────────────────┐       ┌──────────────────┐
│ elements: Map() │──────▶│ elements: Map()  │
│                 │ SYNC  │                  │
│ syncToCanvas()  │   TO  │ WebSocket Broadcast│
└─────────────────┘       └──────────────────┘
        ▲                          │
        │                          │
        └── MISSING SYNC FROM ◀────┘
            Manual Drawing Events
```

### Solution: HTTP Callback Mechanism

**Step 1**: Add reverse sync endpoint to MCP server
**Step 2**: Modify Express server to call MCP endpoint on manual operations
**Step 3**: Implement unified element storage or event bus

### Implementation Details:

#### Express Server Changes (server.js)
```javascript
// Add MCP notification function
async function notifyMCPServer(operation, element) {
  try {
    // MCP server would need an HTTP endpoint for receiving sync
    const response = await fetch('http://localhost:3001/mcp/sync', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ operation, element })
    });
    logger.debug('MCP sync notification sent:', { operation, elementId: element.id });
  } catch (error) {
    logger.warn('MCP sync notification failed:', error.message);
  }
}

// Modify handleManualElementCreated to notify MCP
function handleManualElementCreated(element, originWs) {
  // ... existing code ...
  
  // Notify MCP server of manual element creation
  notifyMCPServer('create', enrichedElement);
}
```

#### MCP Server Changes (index.js)
```javascript
// Add HTTP endpoint for receiving sync from Express server
app.post('/mcp/sync', (req, res) => {
  try {
    const { operation, element } = req.body;
    
    switch (operation) {
      case 'create':
        elements.set(element.id, element);
        logger.info('Received manual element from Express server:', element.id);
        break;
      case 'update':
        if (elements.has(element.id)) {
          elements.set(element.id, element);
          logger.info('Updated manual element from Express server:', element.id);
        }
        break;
      case 'delete':
        elements.delete(element.id);
        logger.info('Deleted manual element from Express server:', element.id);
        break;
    }
    
    res.json({ success: true, synced: true });
  } catch (error) {
    logger.error('MCP sync endpoint error:', error);
    res.status(500).json({ success: false, error: error.message });
  }
});
```

### Alternative: Event Bus Architecture (Future Enhancement)

```javascript
// Unified event bus for both servers
class ExcalidrawEventBus {
  constructor() {
    this.subscribers = new Map();
  }
  
  publish(event, data) {
    this.subscribers.forEach((callback, subscriber) => {
      try {
        callback(event, data);
      } catch (error) {
        logger.error(`Event bus error for ${subscriber}:`, error);
      }
    });
  }
  
  subscribe(subscriber, callback) {
    this.subscribers.set(subscriber, callback);
  }
}

// Shared event bus instance
const eventBus = new ExcalidrawEventBus();

// Express server publishes manual events
eventBus.publish('manual_element_created', enrichedElement);

// MCP server subscribes to manual events
eventBus.subscribe('mcp_server', (event, data) => {
  if (event === 'manual_element_created') {
    elements.set(data.id, data);
  }
});
```

## Phase 3: Testing & Validation

### Test Cases:
1. **Manual Drawing → API Query**: Create shape manually, verify via GET /api/elements
2. **MCP Creation → Manual Update**: Create via MCP, update manually, verify consistency
3. **Concurrent Operations**: Multiple clients creating/updating simultaneously
4. **Error Recovery**: Network failures, server restarts, invalid data

### Success Metrics:
- **Sync Accuracy**: 100% manual drawings appear in API responses
- **Latency**: <100ms propagation time
- **Error Rate**: Zero "element not found" errors
- **Consistency**: Both storage systems always have identical state

## Implementation Priority:

1. **High Priority**: HTTP callback mechanism (2-3 hours)
2. **Medium Priority**: Comprehensive error handling (1-2 hours)  
3. **Low Priority**: Event bus architecture (4-6 hours, future enhancement)

## Risk Mitigation:

- **Graceful Degradation**: If sync fails, operations still work locally
- **Retry Logic**: Automatic retry for failed sync operations
- **Health Checks**: Monitor sync health via existing /health endpoint
- **Logging**: Comprehensive logging for debugging sync issues

## Next Steps:

1. Implement HTTP callback mechanism in both servers
2. Test manual drawing → API query workflow
3. Add error handling and retry logic
4. Document sync architecture for future maintenance

**Status**: Schema fixes completed, bidirectional sync implementation in progress
**Confidence**: 90% for HTTP callback solution, 95% for eliminating current sync issues