# Zipline Integration Guide

This document outlines how to integrate the Skechers Retail Companion with Zipline.

## Architecture Options

### Option 1: iFrame Embedding (Recommended for MVP)

Embed the agent UI as an iFrame within the Zipline application.

**Pros:**
- Quick integration
- Isolated frontend
- Easy to deploy and update

**Cons:**
- Requires token forwarding mechanism
- Cross-origin communication complexity

**Implementation Steps:**

1. **Deploy Agent API**
   ```bash
   # Deploy to AWS using bedrock agentcore
   bedrock-agentcore deploy --agent retail_agent
   ```

2. **Create iFrame Wrapper HTML**
   ```html
   <!DOCTYPE html>
   <html>
   <head>
       <title>Skechers AI Assistant</title>
       <style>
           body { margin: 0; padding: 0; }
           #chat-container { width: 100%; height: 100vh; }
       </style>
   </head>
   <body>
       <div id="chat-container">
           <div id="messages"></div>
           <input type="text" id="user-input" placeholder="Ask about products, inventory..." />
       </div>
       <script src="chat-client.js"></script>
   </body>
   </html>
   ```

3. **Add to Zipline**
   ```html
   <!-- In Zipline -->
   <iframe
       id="skechers-assistant"
       src="https://your-agent-url.com/chat"
       width="100%"
       height="600px"
       frameborder="0">
   </iframe>
   ```

4. **Token Forwarding**
   ```javascript
   // In Zipline parent application
   function initializeAssistant() {
       const iframe = document.getElementById('skechers-assistant');

       // Get Okta token from Zipline session
       const oktaToken = getZiplineOktaToken();

       // Send to iFrame
       iframe.contentWindow.postMessage({
           type: 'OKTA_TOKEN',
           token: oktaToken
       }, 'https://your-agent-url.com');
   }

   // Listen for token requests from iFrame
   window.addEventListener('message', (event) => {
       if (event.data.type === 'REQUEST_TOKEN') {
           const token = getZiplineOktaToken();
           event.source.postMessage({
               type: 'OKTA_TOKEN',
               token: token
           }, event.origin);
       }
   });
   ```

### Option 2: Zipline Native Integration

Integrate directly as a Zipline module/plugin.

**Pros:**
- Seamless user experience
- Direct access to Zipline context
- No cross-origin issues

**Cons:**
- Requires Zipline API/SDK knowledge
- Longer development time
- Dependency on Zipline architecture

**Requirements:**
- Zipline SDK documentation
- API endpoints for module registration
- Zipline authentication flow

### Option 3: Standalone Web App with SSO

Deploy as a separate web application with Okta SSO.

**Pros:**
- Full control over UX
- Can be accessed outside Zipline
- Flexible deployment

**Cons:**
- Users need to navigate away from Zipline
- Context switching between apps

## Authentication Flow

### Current POC Flow
```
User -> Zipline -> iFrame (Agent UI) -> Agent API
                                          |
                                          v
                                    Mock Auth (store_id: STORE-001)
```

### Production Flow with Okta
```
User -> Zipline (Okta Login) -> Store Context Established
                                        |
                                        v
                                  iFrame (Agent UI)
                                        |
                                        v
                                  Forward Okta Token
                                        |
                                        v
                                  Agent API with Auth Middleware
                                        |
                                        v
                                  Validate Token -> Extract Store ID
                                        |
                                        v
                                  Initialize Store-Specific Agent
```

## API Integration Points

### 1. GarPAC Inventory API

**Connection Requirements:**
- Requires Okta authentication to access closed network
- API endpoint: `https://internal.skechers.com/garpac/api`
- Need: API key or service account credentials

**Implementation:**
```python
# In services/inventory_service.py

class GarPACInventoryService(InventoryService):
    def __init__(self, store_id: str, okta_token: str):
        self.store_id = store_id
        self.base_url = "https://internal.skechers.com/garpac/api"
        self.okta_token = okta_token

    def check_inventory(self, sku: str, size: Optional[str] = None):
        headers = {
            "Authorization": f"Bearer {self.okta_token}",
            "Content-Type": "application/json"
        }

        response = requests.get(
            f"{self.base_url}/inventory",
            params={
                "store_id": self.store_id,
                "sku": sku,
                "size": size
            },
            headers=headers
        )

        # Parse and return InventoryItem objects
        return self._parse_response(response.json())
```

### 2. Catalog API (Compass)

**Connection Requirements:**
- Endpoint: TBD
- Authentication: Okta or API key

**Fields Needed:**
- SKU, product name, description
- Category, subcategory, collection
- Available sizes, colors
- Price, style number
- Product features/specs

### 3. Customer Reviews API

**Connection Requirements:**
- Endpoint: TBD
- Authentication method: TBD

**Fields Needed:**
- Product SKU, rating (1-5)
- Review text, reviewer name
- Date, verified purchase flag
- Size purchased, fit feedback

### 4. Purchase History / Loyalty System

**⚠️ Delayed due to PII concerns**

**Requirements for Future Implementation:**
- Customer consent mechanism
- PII data handling compliance
- Audit logging for all access
- Field-level encryption for sensitive data

## Deployment Checklist

### POC Deployment (1 Week)
- [ ] Deploy mock agent to AWS
- [ ] Create simple chat UI
- [ ] Test with Zipline iFrame embedding
- [ ] Validate store context isolation
- [ ] Demo with stakeholders

### MVP Deployment (2-4 Weeks)
- [ ] Integrate GarPAC API
- [ ] Integrate Catalog API
- [ ] Integrate Reviews API
- [ ] Implement Okta authentication
- [ ] Add API Gateway with Lambda authorizer
- [ ] Test with pilot store
- [ ] Monitor and gather feedback

### Production Deployment (6-8 Weeks)
- [ ] Complete all API integrations
- [ ] Implement comprehensive error handling
- [ ] Add monitoring and alerting
- [ ] Load testing and performance optimization
- [ ] Security audit and penetration testing
- [ ] Documentation and training materials
- [ ] Gradual rollout to all stores
- [ ] Analytics and success metrics tracking

## Store Context Management

Each store gets isolated data:

```python
# Store STORE-001 can only see:
- Inventory for STORE-001
- Same catalog for all stores
- Same reviews for all stores
- Purchase history for STORE-001 customers only (when implemented)

# Validation happens at multiple levels:
1. Okta token validation (store_id in claims)
2. Agent cache (separate agent per store)
3. Service layer (store_id parameter required)
4. Database queries (WHERE store_id = ?)
```

## Next Steps

1. **Week 1 (Current):**
   - Complete POC with mock data ✅
   - Test locally
   - Deploy to AWS dev environment

2. **Week 2:**
   - Get API documentation from Skechers IT
   - Set up VPN/network access to internal APIs
   - Implement first API integration (recommend: GarPAC)

3. **Week 3:**
   - Complete API integrations
   - Implement Okta auth
   - Create simple chat UI

4. **Week 4:**
   - Integration testing with Zipline
   - Pilot with 1-2 stores
   - Gather feedback and iterate

## Questions for Skechers IT Team

1. **Zipline Integration:**
   - What is Zipline's architecture? Web app? Desktop app?
   - Can Zipline embed iFrames?
   - Does Zipline have a plugin/module system?
   - Can we access Zipline's Okta session/token?

2. **API Access:**
   - What are the exact API endpoints?
   - What authentication method for service-to-service calls?
   - API rate limits?
   - Test vs. production environments?

3. **Network:**
   - Where should the agent be hosted (AWS region)?
   - VPN required or direct connectivity?
   - Firewall rules needed?

4. **Data:**
   - What's the data refresh rate for inventory?
   - Are there any data residency requirements?
   - Logging and audit requirements?
