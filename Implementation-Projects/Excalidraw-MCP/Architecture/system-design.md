# Excalidraw MCP System Architecture

## 🏛️ **Overall System Design**

### **Component Architecture**
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   AI Agent      │───▶│   MCP Server     │───▶│  Canvas Server  │
│   (Claude)      │    │  (src/index.js) │    │ (src/server.js) │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                         │
                                                         ▼
                                               ┌─────────────────┐
                                               │  Frontend       │
                                               │  (React + WS)   │
                                               └─────────────────┘
```

### **Technology Stack**

#### **Backend Components**
- **Express.js**: Canvas server with REST API + WebSocket
- **Node.js**: Runtime environment
- **MCP Protocol**: Standard Model Context Protocol implementation
- **WebSocket**: Real-time bidirectional communication
- **In-memory Storage**: Element state management

#### **Frontend Components** 
- **React 18**: Modern UI framework
- **Vite**: Build tool and dev server
- **@excalidraw/excalidraw**: Official Excalidraw package
- **WebSocket Client**: Real-time canvas synchronization

## 🔄 **Data Flow Analysis**

### **Current Working Flow (API → Canvas)**
```
1. MCP Agent → POST /api/elements → Server validates element
2. Server → stores element → broadcasts via WebSocket
3. Frontend → receives WebSocket message → updates canvas
4. User sees new element appear in real-time
```

### **Broken Flow (Canvas → API)**
```
1. User draws on canvas → ❌ No onChange handler
2. ❌ No WebSocket send → Server never notified
3. ❌ Manual elements stay local → API never receives them
4. Element exists only in browser memory
```

### **Required Bidirectional Flow**
```
1. User draws → onChange handler → WebSocket send
2. Server receives → validates → stores element
3. Server broadcasts → other clients update
4. API endpoint returns all elements (manual + API)
```

## 📊 **Element Lifecycle Management**

### **Current Element States**
- **API-Created Elements**: Full lifecycle (create/read/update/delete)
- **Manual Elements**: Create-only (local browser state)
- **WebSocket Elements**: Receive-only (from server broadcasts)

### **Target Element States**
- **All Elements**: Complete bidirectional lifecycle
- **Unified Storage**: Server as single source of truth
- **Real-time Sync**: Immediate propagation across all clients

## 🌊 **WebSocket Communication Protocol**

### **Current Messages (Server → Client)**
```javascript
{
  type: 'element_created',
  element: { /* full element data */ }
}

{
  type: 'element_updated', 
  element: { /* updated element data */ }
}

{
  type: 'element_deleted',
  elementId: 'element-id'
}
```

### **Required Messages (Client → Server)**
```javascript
{
  type: 'manual_element_created',
  element: { /* excalidraw element data */ }
}

{
  type: 'manual_element_updated',
  element: { /* modified element data */ }
}

{
  type: 'manual_element_deleted',
  elementId: 'element-id'
}
```

## 🗄️ **Data Storage Architecture**

### **Current Storage Pattern**
```javascript
// Server-side (Map-based)
const elements = new Map();
elements.set(elementId, elementData);

// Frontend-side (Excalidraw internal)
// Manual elements stored in Excalidraw's internal state
// No server persistence
```

### **Enhanced Storage Pattern**
```javascript
// Unified server storage
const elements = new Map();

// Element metadata tracking
const elementMetadata = {
  source: 'api' | 'manual',
  created: timestamp,
  lastModified: timestamp,
  version: number
};
```

## 🔧 **API Endpoint Architecture**

### **Current REST Endpoints**
| Method | Endpoint | Status | Description |
|--------|----------|--------|-------------|
| `GET` | `/api/elements` | ✅ | Returns API-created elements only |
| `POST` | `/api/elements` | ✅ | Creates new elements |
| `PUT` | `/api/elements/:id` | ✅ | Updates existing elements |
| `DELETE` | `/api/elements/:id` | ✅ | Deletes elements |
| `POST` | `/api/elements/batch` | ✅ | Batch element creation |

### **Enhanced API Behavior**
| Method | Endpoint | Target | Description |
|--------|----------|--------|-------------|
| `GET` | `/api/elements` | 🎯 | Returns ALL elements (API + manual) |
| `POST` | `/api/elements` | ✅ | Creates + broadcasts to canvas |
| `PUT` | `/api/elements/:id` | 🎯 | Updates any element type |
| `DELETE` | `/api/elements/:id` | 🎯 | Deletes any element type |

## 🎨 **Frontend Architecture Details**

### **Current Component Structure**
```jsx
App.jsx
├── useState(elements) // API elements only
├── useWebSocket() // Receives server broadcasts
├── <Excalidraw /> // No onChange handler
└── useEffect() // Loads initial elements
```

### **Enhanced Component Structure**
```jsx
App.jsx
├── useState(allElements) // Combined API + manual elements
├── useWebSocket() // Bidirectional communication
├── <Excalidraw onChange={handleCanvasChange} />
├── useElementDiff() // Detects manual changes
└── useSync() // Manages bidirectional sync
```

## 🚀 **Performance Considerations**

### **WebSocket Traffic Optimization**
- **Debouncing**: Batch rapid element changes
- **Differential Updates**: Send only changed properties
- **Connection Pooling**: Efficient WebSocket management
- **Message Compression**: Reduce bandwidth usage

### **Element Processing Efficiency**
- **Lazy Loading**: Load elements on demand
- **Memory Management**: Clean up unused elements
- **Update Batching**: Group multiple changes
- **Collision Detection**: Prevent duplicate processing

## 🔒 **Security & Validation**

### **Element Validation Pipeline**
```javascript
const validateElement = (element) => {
  // Type validation
  // Bounds checking
  // Sanitization
  // Permission verification
};
```

### **WebSocket Security**
- **Origin Validation**: Verify request origins
- **Message Validation**: Sanitize incoming data
- **Rate Limiting**: Prevent spam/abuse
- **Error Handling**: Graceful failure modes

## 📈 **Scalability Architecture**

### **Current Limitations**
- **Single Server**: No horizontal scaling
- **In-Memory Storage**: No persistence
- **No Load Balancing**: Single point of failure

### **Future Enhancements**
- **Database Integration**: Persistent element storage
- **Redis Caching**: Distributed element cache
- **Load Balancer**: Multiple server instances
- **Event Sourcing**: Element change history

---

**🎯 Architecture Status**: Foundation solid, bidirectional sync requires frontend onChange implementation and backend WebSocket message handling to achieve complete visual intelligence collaboration.**