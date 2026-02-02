# Chain of Thought (Extended Thinking) Feature

## Overview

The retail companion now displays the agent's reasoning process through an expandable "Chain of Thought" UI component. This helps store associates understand how the agent arrives at its recommendations.

## How It Works

### Backend (Agent Configuration)

The agent uses Claude's extended thinking capability to reason through questions before responding:

```python
# Enable extended thinking in the model
model = BedrockModel(
    model_id="us.anthropic.claude-3-5-sonnet-20241022-v2:0",
    region_name="us-east-2",
    thinking={
        "type": "enabled",
        "budget_tokens": 5000
    }
)
```

The agent outputs its reasoning in `<thinking>` tags:

```
<thinking>
The associate is asking about a specific product by SKU.
I should:
1. Use get_product_details tool to get product information
2. Check current inventory levels
3. Include customer reviews if available
</thinking>

[Response to user here...]
```

### Frontend (React UI)

The MessageList component automatically detects and parses `<thinking>` blocks:

```javascript
const thinkingRegex = /<thinking>([\s\S]*?)<\/thinking>/g;
```

Displays as a collapsible "Chain of Thought" button:
- **Collapsed**: Shows "Chain of Thought" with chevron-down icon
- **Expanded**: Shows the agent's reasoning with chevron-up icon

## UI Design

The thinking block uses a purple theme to match the overall design:

- **Background**: Light purple (#f5f3ff)
- **Border**: Purple (#c4b5fd)
- **Toggle button**: Purple text (#6d28d9)
- **Hover state**: Lighter purple background
- **Content area**: White background with markdown support

## Example Usage

### Query: "Show me running shoes"

**Agent's thinking (collapsed by default)**:
```
The associate wants to browse running shoes:
1. Use search_products tool with query "running"
2. Will return PRODUCT_GRID with matching products
3. Should mention key features like cushioning
```

**Visible response**:
[Product grid showing running shoes]

Found 2 running shoes in stock. The Max Cushioning Elite features...

## Benefits

1. **Transparency**: Associates can see how recommendations are made
2. **Trust**: Understanding the reasoning builds confidence
3. **Learning**: Associates learn product knowledge patterns
4. **Debugging**: Easy to spot if agent misunderstood the query
5. **Training**: Useful for training new associates

## Technical Details

### Parsing Order

The MessageList component parses in this order:
1. PRODUCT_CARD blocks
2. PRODUCT_GRID blocks
3. THINKING blocks
4. Regular markdown text

All blocks are sorted by position and rendered in the correct order.

### Multiple Thinking Blocks

If the agent uses multiple thinking blocks (e.g., for complex multi-step queries), each will be displayed as a separate expandable section.

### Thinking Budget

The thinking budget is set to 5000 tokens, which allows for detailed reasoning without excessive API costs. Adjust this in retail_agent_simple.py:

```python
thinking={
    "type": "enabled",
    "budget_tokens": 5000  # Adjust as needed
}
```

## Configuration

### Enable/Disable Thinking

To disable extended thinking:

```python
# Option 1: Don't include thinking parameter
model = BedrockModel(
    model_id="us.anthropic.claude-3-5-sonnet-20241022-v2:0",
    region_name="us-east-2"
)

# Option 2: Set to disabled
thinking={"type": "disabled"}
```

### Hide Thinking in UI

To hide thinking blocks in the UI (but still use them internally), remove the thinking block rendering in MessageList.js:

```javascript
// Comment out this condition:
// } else if (part.type === 'thinking') {
//   return <ThinkingBlock key={partIdx} content={part.content} />;
```

## System Prompt

The system prompt encourages the agent to use thinking:

```
**IMPORTANT: Use extended thinking to reason through questions:**
Use your thinking capability to work through:
1. What is the associate asking for?
2. Which tools do I need to use?
3. What data do I need to gather?
4. How should I present the information clearly?

Your thinking will be visible to users, so make it clear and helpful.
```

## Example Thinking Patterns

### Product Search
```
<thinking>
Associate wants to search for products with "memory foam":
- Use search_products tool with query "memory foam"
- This will search in features, description, name
- Should find Work shoes and Athletic shoes with Memory Foam
- Return as product grid since multiple results expected
</thinking>
```

### Inventory Check
```
<thinking>
Associate checking inventory for SKU-216011, size 9:
- Use check_inventory tool with sku, size parameters
- Need to show both floor and backroom quantities
- If backroom items exist, remind them to retrieve
- Also show product details so they know what they're looking for
</thinking>
```

### Upsell Recommendation
```
<thinking>
Customer is looking at Go Walk 6 ($75):
- Use suggest_upsell to find premium alternatives
- Max Cushioning Elite ($95) is good option - only $20 more
- Emphasize better cushioning and running capability
- Make sure to check stock before recommending
</thinking>
```

## Testing

Run the test script to verify thinking parsing:

```bash
python test_extended_thinking.py
```

Test in the UI:
1. Start backend: `python api_server.py`
2. Start frontend: `cd frontend && npm start`
3. Ask any question
4. Look for "Chain of Thought" button in the response
5. Click to expand and see the agent's reasoning

## Future Enhancements

1. **Auto-expand on errors**: Automatically show thinking when agent encounters errors
2. **Thinking analytics**: Track which reasoning patterns lead to best outcomes
3. **Thinking templates**: Predefined reasoning structures for common queries
4. **Thinking history**: Save successful reasoning patterns for training
5. **Confidence indicators**: Show agent's confidence level in its reasoning
6. **Interactive thinking**: Allow associates to ask follow-up questions about the reasoning

## Accessibility

The thinking toggle button:
- Uses semantic button element
- Has clear visual indication of expanded/collapsed state
- Keyboard accessible (Tab to focus, Enter to toggle)
- Screen reader friendly with descriptive text

## Performance

- Thinking blocks don't impact initial render time
- Collapsed by default to minimize visual clutter
- Only renders markdown when expanded
- No impact on API response time (thinking runs in parallel)
