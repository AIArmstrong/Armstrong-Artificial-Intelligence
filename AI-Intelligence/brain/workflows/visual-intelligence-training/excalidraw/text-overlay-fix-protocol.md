# Text Overlay Fix Protocol
*Guaranteed Text Visibility Strategy for Excalidraw Visualizations*

## Critical Learning from User Feedback
**Problem**: Shapes without visible text labels are meaningless abstract forms
**Solution**: Separate text elements positioned over shapes for guaranteed visibility

## Text Overlay Implementation Strategy

### Step 1: Shape Creation
```bash
# Create shape without relying on embedded text
curl -X POST http://localhost:3000/api/elements -d '{
  "type": "ellipse",
  "x": 500, "y": 300, "width": 220, "height": 120,
  "backgroundColor": "#e7f3ff", "strokeColor": "#1e88e5", 
  "strokeWidth": 3, "opacity": 100
}'
```

### Step 2: Separate Text Element Creation
```bash
# Create standalone text element positioned at shape center
curl -X POST http://localhost:3000/api/elements -d '{
  "type": "text",
  "x": 590, "y": 340,  # Center of shape: (500+220/2, 300+120/2)
  "width": 120, "height": 40,
  "backgroundColor": "transparent", "strokeColor": "#000000",
  "strokeWidth": 0, "opacity": 100,
  "text": "AAI CORE"
}'
```

### Step 3: Verification Protocol
- Check that text element appears as separate entry in API
- Visual verification that text is actually displayed
- Adjust positioning if text doesn't align properly with shape

## Coordinate Calculation for Text Positioning

### Center Point Formula
```
text_x = shape_x + (shape_width / 2) - (text_width / 2)
text_y = shape_y + (shape_height / 2) - (text_height / 2)
```

### AAI Architecture Text Positioning Map
```yaml
core_element:
  shape: {x: 500, y: 300, width: 220, height: 120}
  text: {x: 590, y: 340, text: "AAI CORE"}

agents:
  athena:
    shape: {x: 320, y: 150, width: 140, height: 80}
    text: {x: 390, y: 170, text: "ATHENA"}
  
  apollo:
    shape: {x: 650, y: 150, width: 140, height: 80} 
    text: {x: 720, y: 170, text: "APOLLO"}
    
  artemis:
    shape: {x: 780, y: 300, width: 140, height: 80}
    text: {x: 850, y: 320, text: "ARTEMIS"}
```

## Implementation Checklist
- [ ] Create shape element
- [ ] Calculate center coordinates  
- [ ] Create separate text element at center
- [ ] Verify text visibility
- [ ] Adjust positioning if needed
- [ ] Repeat for all system components

This protocol ensures that text labels are actually visible and serve their critical communication purpose.