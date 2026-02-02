# Example API Requests

This document shows example API requests and responses for the Skechers Retail Companion.

## API Endpoint

**Development:** `https://your-agent-dev.bedrock-agentcore.us-east-2.amazonaws.com/invoke`
**Production:** `https://your-agent-prod.bedrock-agentcore.us-east-2.amazonaws.com/invoke`

## Authentication

All requests require an Okta JWT token in the Authorization header:

```http
POST /invoke
Authorization: Bearer <okta-jwt-token>
Content-Type: application/json
```

## Request Format

```json
{
    "prompt": "User's question or request",
    "store_id": "STORE-001",  // Optional in production (extracted from token)
    "session_id": "unique-session-id"  // Optional for conversation continuity
}
```

## Example Requests & Responses

### 1. Inventory Check

**Request:**
```json
{
    "prompt": "Do we have Go Walk 6 in size 9?",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "📦 **Go Walk 6 - Iconic Vision** (SKU: SKU-216011)\n\n**Availability:**\n✅ Size 9 - Navy/Grey: 3 available\n   - FLOOR (3 available)\n\n💡 Total available: 3 units",
    "store_id": "STORE-001"
}
```

### 2. Product Search

**Request:**
```json
{
    "prompt": "Show me our running shoes",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "🔍 Found 1 product(s) matching 'running shoes':\n\n**Max Cushioning Elite**\nSKU: SKU-220185 | Style: 220185\nPrice: $95.00\nCategory: Running - Men's\n⭐ Rating: 4.9/5.0\nColors: Black/White, Navy/Blue, Grey/Orange\nSizes: 8, 9, 10, 11, 12, 13",
    "store_id": "STORE-001"
}
```

### 3. Customer Reviews

**Request:**
```json
{
    "prompt": "What do customers say about SKU-220185?",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "⭐ **Reviews for Max Cushioning Elite**\n\nAverage Rating: 4.9/5.0 (2 reviews)\n\n**Fit Feedback:**\n  • True to size: 100.0%\n\n**Recent Reviews:**\n\n⭐⭐⭐⭐⭐ (4.9/5.0) - Michael T.\nAmazing cushioning for running! Feels like walking on clouds. Great for long distance.\nSize purchased: 10 | Fit: True To Size\nDate: 2026-01-18\n\n⭐⭐⭐⭐⭐ (5.0/5.0) - David R.\nBest running shoes I've purchased. The responsive cushioning really helps with my knee pain.\nSize purchased: 11 | Fit: True To Size\nDate: 2026-01-25",
    "store_id": "STORE-001"
}
```

### 4. Upsell Recommendation

**Request:**
```json
{
    "prompt": "Customer is looking at the Go Walk 6 (SKU-216011). Any premium alternatives?",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "💎 **Premium Alternatives to Go Walk 6 - Iconic Vision**\n\nCurrently viewing: **Go Walk 6 - Iconic Vision** - $75.00\n\n**1. Max Cushioning Elite**\nPrice: $95.00 (+$20.00)\nSKU: SKU-220185\n\n💡 For just $20.00 more, you can upgrade to the Max Cushioning Elite. It includes ULTRA GO cushioning platform, Engineered mesh upper.\n\n**Additional Benefits:**\n  • ULTRA GO cushioning platform\n  • Engineered mesh upper",
    "store_id": "STORE-001"
}
```

### 5. Cross-sell Recommendation

**Request:**
```json
{
    "prompt": "Customer bought work shoes SKU-76576. What else might they like?",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "🛍️ **Customers Also Love (with Work: Sure Track - Trickel)**\n\n**1. Arch Fit - Motley**\nPrice: $90.00\nCategory: Casual\nSKU: SKU-232043\n\n💡 Customers who bought Work shoes also love our Casual line. Perfect for everyday wear while your Work: Sure Track - Trickel handles long work shifts.\n\n🎁 Bundle deal: $147.50 (save $7.50!)",
    "store_id": "STORE-001"
}
```

### 6. Bundle Suggestion

**Request:**
```json
{
    "prompt": "Suggest a bundle with SKU-216011",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "🎁 **Complete Your Collection**\n\nStarting with: **Go Walk 6 - Iconic Vision** ($75.00)\n\n**Bundle 1: Add Max Cushioning Elite**\nIndividual price: $95.00\nBundle total: $170.00\nYour price: $153.00\n**Save $17.00!**\n\n💡 Complete your collection: Walking shoes for daily walks and exercise and Running shoes for running and intense workouts",
    "store_id": "STORE-001"
}
```

### 7. Backroom Inventory

**Request:**
```json
{
    "prompt": "What's in the backroom?",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "🏪 **Backroom Inventory:**\n\n**Go Walk 6 - Iconic Vision** (SKU-216011)\n  - Size 10, Navy/Grey: 6 available\n\n**Work: Sure Track - Trickel** (SKU-76576)\n  - Size 9, Black: 5 available",
    "store_id": "STORE-001"
}
```

### 8. Complex Query

**Request:**
```json
{
    "prompt": "Customer wants walking shoes under $80 with good reviews. Check what we have in stock and show me the best option.",
    "store_id": "STORE-001"
}
```

**Response:**
```json
{
    "result": "Based on your criteria, I recommend the **Go Walk 6 - Iconic Vision** (SKU-216011):\n\n✅ **Price:** $75.00 (under $80)\n✅ **Rating:** 4.8/5.0 with excellent reviews\n✅ **In Stock:** Available in multiple sizes\n\n**Inventory:**\n- Size 8: 5 units on floor\n- Size 9: 3 units on floor\n- Size 10: 6 units in backroom\n\n**Customer Feedback:**\n- \"Most comfortable walking shoes I've ever owned!\"\n- \"Perfect for daily walks\"\n- 67% say true to size\n\n**Key Features:**\n- Air-Cooled Goga Mat insole\n- ULTRA GO cushioning\n- Machine washable\n\nWould you like me to suggest any complementary products or show alternatives?",
    "store_id": "STORE-001"
}
```

### 9. Multi-turn Conversation

**Turn 1:**
```json
{
    "prompt": "I need shoes for someone who works in a restaurant",
    "store_id": "STORE-001",
    "session_id": "session-abc123"
}
```

**Response 1:**
```json
{
    "result": "For restaurant work, I recommend our **Work: Sure Track - Trickel** (SKU-76576):\n\n✅ Slip-resistant outsole - crucial for restaurant environments\n✅ Memory Foam insole for all-day comfort\n✅ Electrical hazard safe\n✅ Only $65.00\n\n**Available in store:**\n- Size 8: 7 units on floor\n- Size 9: 5 units in backroom\n\nCustomers love these for long shifts! Rating: 4.9/5.0",
    "store_id": "STORE-001",
    "session_id": "session-abc123"
}
```

**Turn 2:**
```json
{
    "prompt": "Do we have size 9?",
    "store_id": "STORE-001",
    "session_id": "session-abc123"
}
```

**Response 2:**
```json
{
    "result": "Yes! We have the Work: Sure Track (SKU-76576) in size 9:\n\n✅ Size 9, Black: 5 units available\n⚠️ Note: These are in the BACKROOM - you'll need to retrieve them\n\nWould you like me to suggest any other products the customer might need?",
    "store_id": "STORE-001",
    "session_id": "session-abc123"
}
```

## Error Responses

### Invalid SKU
```json
{
    "result": "Product with SKU INVALID-123 not found in catalog.",
    "store_id": "STORE-001"
}
```

### Out of Stock
```json
{
    "result": "❌ Go Walk 6 - Iconic Vision (SKU: SKU-216011) is currently OUT OF STOCK.",
    "store_id": "STORE-001"
}
```

### Authentication Error
```json
{
    "error": "Invalid or expired token",
    "status": 401
}
```

### Missing Store Context
```json
{
    "error": "Unable to determine store context from token",
    "status": 400
}
```

## Testing with cURL

### Basic Request
```bash
curl -X POST https://your-agent.bedrock-agentcore.amazonaws.com/invoke \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_OKTA_TOKEN" \
  -d '{
    "prompt": "Do we have Go Walk 6 in size 9?",
    "store_id": "STORE-001"
  }'
```

### With Session
```bash
curl -X POST https://your-agent.bedrock-agentcore.amazonaws.com/invoke \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_OKTA_TOKEN" \
  -d '{
    "prompt": "What do customers say about that?",
    "store_id": "STORE-001",
    "session_id": "my-session-123"
  }'
```

## Testing Locally (POC Mode)

For POC testing without Okta:

```python
from retail_agent import invoke

# Test payload
payload = {
    "prompt": "Do we have Go Walk 6 in size 9?",
    "store_id": "STORE-001"
}

result = invoke(payload)
print(result["result"])
```

## Integration Code Examples

### JavaScript (Zipline iFrame)

```javascript
// Send request to agent
async function queryAgent(prompt) {
    const oktaToken = await getOktaToken(); // Get from Zipline session

    const response = await fetch('https://your-agent.amazonaws.com/invoke', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${oktaToken}`
        },
        body: JSON.stringify({
            prompt: prompt,
            session_id: getCurrentSessionId()
        })
    });

    const data = await response.json();
    return data.result;
}

// Usage
const result = await queryAgent("Do we have Go Walk 6 in size 9?");
console.log(result);
```

### Python (Backend Integration)

```python
import requests

def query_agent(prompt, okta_token, store_id=None):
    """Query the retail companion agent"""
    url = "https://your-agent.amazonaws.com/invoke"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {okta_token}"
    }

    payload = {
        "prompt": prompt
    }

    if store_id:
        payload["store_id"] = store_id

    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()

    return response.json()["result"]

# Usage
result = query_agent(
    "Do we have Go Walk 6 in size 9?",
    okta_token="your-token-here"
)
print(result)
```

## Response Time Expectations

- Simple queries (inventory check): < 2 seconds
- Complex queries (search + recommendations): 3-5 seconds
- Multi-tool queries: 5-8 seconds

For production, implement:
- Response streaming for long queries
- Loading indicators in UI
- Timeout handling (30s max)
