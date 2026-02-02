# Skechers Retail Store Companion

An AI-powered retail assistant for Skechers store associates to improve customer service and drive sales through intelligent product recommendations.

## Overview

This agent helps store associates:
- **Find Product Information** - Quickly look up product details, features, and specifications
- **Check Inventory** - Real-time inventory lookup including backroom items
- **Answer Customer Questions** - Get customer reviews, fit feedback, and sizing information
- **Increase Sales** - Intelligent upsell and cross-sell recommendations

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                          Zipline UI                             │
│                    (Store Associate Interface)                  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ Okta Token
                             │
┌────────────────────────────┴────────────────────────────────────┐
│                      Agent API (AgentCore)                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Auth Middleware (Okta JWT Validation)                   │  │
│  └────────────────────────┬─────────────────────────────────┘  │
│                           │                                     │
│  ┌────────────────────────┴─────────────────────────────────┐  │
│  │  Store Context (Multi-tenant Isolation)                  │  │
│  │  - Extract store_id from token                           │  │
│  │  - Initialize store-specific agent                       │  │
│  └────────────────────────┬─────────────────────────────────┘  │
│                           │                                     │
│  ┌────────────────────────┴─────────────────────────────────┐  │
│  │  Strands Agent with Tools                                │  │
│  │  - Inventory tools                                       │  │
│  │  - Product search tools                                  │  │
│  │  - Recommendation tools                                  │  │
│  └────────────┬──────────────┬──────────────┬────────────────┘  │
└───────────────┼──────────────┼──────────────┼───────────────────┘
                │              │              │
        ┌───────┴──────┐ ┌────┴──────┐ ┌────┴──────────┐
        │   GarPAC     │ │  Catalog  │ │   Reviews     │
        │  Inventory   │ │    API    │ │     API       │
        │     API      │ │ (Compass) │ │               │
        └──────────────┘ └───────────┘ └───────────────┘
```

## Project Structure

```
.
├── retail_agent.py              # Main agent entrypoint
├── my_agent.py                  # Original simple agent (backup)
├── models/
│   ├── product.py              # Data models (Product, InventoryItem, etc.)
│   └── __init__.py
├── services/
│   ├── inventory_service.py    # GarPAC inventory integration
│   ├── catalog_service.py      # Catalog API integration
│   ├── reviews_service.py      # Reviews API integration
│   ├── recommendation_service.py # Upsell/cross-sell logic
│   └── __init__.py
├── tools/
│   ├── inventory_tools.py      # Inventory lookup tools
│   ├── product_tools.py        # Product search tools
│   ├── recommendation_tools.py # Recommendation tools
│   └── __init__.py
├── config/
│   ├── okta_config.py          # Okta authentication setup
│   └── zipline_integration.md  # Integration guide
├── tests/
│   └── test_agent.py           # Test suite
├── README_RETAIL.md            # This file
└── requirements.txt            # Python dependencies
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Locally (POC Mode)

```bash
# Run with mock data
python retail_agent.py
```

### 3. Test the Agent

```bash
# Run test suite
python tests/test_agent.py
```

### 4. Deploy to AWS

```bash
# Update .bedrock_agentcore.yaml entrypoint to retail_agent.py
bedrock-agentcore deploy
```

## Features

### 1. Inventory Management

**Check Product Availability:**
```
Associate: "Do we have the Go Walk 6 in size 9?"
Agent: [Checks inventory] "Yes! We have 3 units of Go Walk 6 in size 9, Navy/Grey color on the floor."
```

**Find Backroom Items:**
```
Associate: "What do we have in the backroom?"
Agent: [Lists all backroom inventory with locations]
```

### 2. Product Information

**Search Products:**
```
Associate: "Show me our work shoes"
Agent: [Lists all work category shoes with prices and ratings]
```

**Get Product Details:**
```
Associate: "Tell me about SKU-76576"
Agent: [Shows full details: Work Sure Track, features, pricing, reviews]
```

### 3. Customer Reviews

**Get Customer Feedback:**
```
Associate: "What do customers say about the D'Lites?"
Agent: [Shows ratings, reviews, and fit feedback: "4.7/5 stars, 85% say true to size"]
```

### 4. Intelligent Recommendations

**Upsell Opportunities:**
```
Associate: "Customer is looking at the Go Walk 6"
Agent: [Suggests] "Consider showing the Max Cushioning Elite for $20 more - it has enhanced ULTRA GO cushioning and is great for customers who want premium comfort."
```

**Cross-sell Opportunities:**
```
Associate: "Customer bought work shoes"
Agent: [Suggests] "Customers who buy work shoes often love our Casual line for off-work hours. May I suggest the Arch Fit Motley?"
```

**Bundle Deals:**
```
Associate: "Any bundle opportunities?"
Agent: "Bundle the Go Walk 6 with Summits slip-ons for a complete active lifestyle package. Total: $145, save $10!"
```

## Configuration

### Store Context

Each store gets isolated inventory data. Store ID is extracted from Okta token claims.

**POC Mode:** Uses default `STORE-001`

**Production:** Automatically extracts from Okta JWT:
```python
{
    "sub": "store-user@skechers.com",
    "store_id": "STORE-123",  # Custom Okta claim
    "groups": ["store-associates"]
}
```

### API Integration

**Current State (POC):** Mock data in services

**Production Integration Required:**

1. **GarPAC Inventory API**
   - Endpoint: `https://internal.skechers.com/garpac/api`
   - Auth: Okta token
   - Update: `services/inventory_service.py` - uncomment `GarPACInventoryService`

2. **Catalog API (Compass)**
   - Endpoint: TBD
   - Auth: TBD
   - Update: `services/catalog_service.py` - uncomment `CompassCatalogService`

3. **Customer Reviews API**
   - Endpoint: TBD
   - Auth: TBD
   - Update: `services/reviews_service.py` - uncomment `CustomerReviewsService`

### Environment Variables

```bash
# Okta Configuration
export OKTA_DOMAIN="skechers.okta.com"
export OKTA_CLIENT_ID="your-client-id"
export OKTA_ISSUER="https://skechers.okta.com/oauth2/default"

# API Configuration
export GARPAC_API_URL="https://internal.skechers.com/garpac/api"
export CATALOG_API_URL="https://internal.skechers.com/catalog/api"
export REVIEWS_API_URL="https://internal.skechers.com/reviews/api"

# AWS Configuration (already in .bedrock_agentcore.yaml)
export AWS_REGION="us-east-2"
export AWS_ACCOUNT_ID="818028932010"
```

## Testing

### Manual Testing

Test with example queries:

```bash
# Test inventory lookup
python -c "
from retail_agent import create_agent_for_store
agent = create_agent_for_store('STORE-001')
result = agent('Do we have Go Walk 6 in size 9?')
print(result.message)
"
```

### Example Test Queries

1. **Inventory:**
   - "Do we have SKU-216011 in size 8?"
   - "Check inventory for Go Walk shoes"
   - "What's in the backroom?"

2. **Product Search:**
   - "Show me running shoes"
   - "Tell me about the Max Cushioning Elite"
   - "What work shoes do we carry?"

3. **Reviews:**
   - "What do customers say about the D'Lites?"
   - "Are the Go Walk shoes true to size?"
   - "Show reviews for SKU-220185"

4. **Recommendations:**
   - "Customer is looking at SKU-216011, any upsell opportunities?"
   - "What goes well with work shoes?"
   - "Suggest a bundle with the Arch Fit"

## Deployment

### Development Deployment

```bash
# Test locally first
python retail_agent.py

# Deploy to dev environment
bedrock-agentcore deploy --environment dev
```

### Production Deployment

1. **Update configuration** in `.bedrock_agentcore.yaml`:
   ```yaml
   entrypoint: /Users/anthonyisaiahloya/agentcore-quickstart/retail_agent.py
   ```

2. **Set environment variables** in AWS Systems Manager Parameter Store

3. **Deploy:**
   ```bash
   bedrock-agentcore deploy --environment prod
   ```

4. **Configure API Gateway** with Lambda authorizer for Okta validation

5. **Test authentication flow** with real Okta tokens

### Zipline Integration

See `config/zipline_integration.md` for detailed integration steps.

**Quick Summary:**
1. Deploy agent API to AWS
2. Create iFrame wrapper for chat UI
3. Embed iFrame in Zipline
4. Forward Okta token from Zipline to iFrame
5. Test end-to-end flow

## Security & Compliance

### Data Isolation

- **Store-level isolation:** Each store can only access its own inventory
- **Token validation:** All requests require valid Okta JWT
- **Audit logging:** All queries logged with store_id and user

### PII Handling

⚠️ **Customer data integration delayed** due to PII concerns.

When implementing:
- Require explicit customer consent
- Implement field-level encryption
- Add audit trails for all PII access
- Follow GDPR/CCPA requirements
- Consider data minimization

### Security Checklist

- [ ] Okta JWT validation implemented
- [ ] API Gateway with Lambda authorizer
- [ ] Store context validation (prevent cross-store access)
- [ ] HTTPS only (TLS 1.2+)
- [ ] Rate limiting configured
- [ ] Error messages don't leak sensitive info
- [ ] Audit logging to CloudWatch
- [ ] Secrets in AWS Secrets Manager (not env vars)
- [ ] Regular security audits

## Monitoring & Analytics

### Key Metrics

Track these for success measurement:

1. **Usage Metrics:**
   - Queries per day per store
   - Most common query types
   - Average response time

2. **Business Metrics:**
   - Upsell acceptance rate
   - Cross-sell acceptance rate
   - Average basket size impact

3. **Quality Metrics:**
   - User satisfaction ratings
   - Error rate
   - Tool usage patterns

### Implementation

Add to `retail_agent.py`:

```python
import boto3
cloudwatch = boto3.client('cloudwatch')

def log_metric(metric_name, value, store_id):
    cloudwatch.put_metric_data(
        Namespace='SketchersRetailCompanion',
        MetricData=[{
            'MetricName': metric_name,
            'Value': value,
            'Dimensions': [{'Name': 'StoreId', 'Value': store_id}]
        }]
    )
```

## Roadmap

### ✅ Phase 1: POC (Week 1)
- Mock data services
- Basic agent with all tools
- Local testing
- Documentation

### 🔄 Phase 2: MVP (Weeks 2-4)
- GarPAC API integration
- Catalog API integration
- Reviews API integration
- Okta authentication
- Zipline integration
- Pilot with 1-2 stores

### 📅 Phase 3: Production (Weeks 5-8)
- All stores rollout
- Purchase history integration (with PII safeguards)
- Advanced analytics
- Mobile app support
- Voice interface exploration

### 🚀 Phase 4: Future Enhancements
- Predictive inventory recommendations
- AI-powered visual search
- Personalized customer recommendations
- Integration with BOPUS/BOPACK/Omniorder
- Multi-language support
- Advanced reporting dashboard

## Support

### Common Issues

**"Product not found"**
- Check SKU format
- Verify product is in catalog
- Try searching by name instead

**"No inventory available"**
- Check if product is in backroom
- Verify store_id is correct
- Refresh inventory data

**"Authentication failed"**
- Verify Okta token is valid
- Check token hasn't expired
- Confirm store_id claim exists

### Getting Help

1. Check logs in CloudWatch
2. Review `config/zipline_integration.md`
3. Contact development team
4. Submit issue with:
   - Store ID
   - Query that failed
   - Error message
   - Timestamp

## License

Proprietary - Skechers USA, Inc.

## Contributors

- Development Team
- Skechers IT Team
- Store Operations Team

---

**Questions or feedback?** Contact the development team or open an issue in the project repository.
