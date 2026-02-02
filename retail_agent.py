"""Skechers Retail Store Companion Agent"""
from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent
from strands.models import BedrockModel
from typing import Optional

# Import services
from services import (
    InventoryService,
    CatalogService,
    ReviewsService,
    RecommendationService
)

# Import tools
from tools import (
    create_inventory_tools,
    create_product_tools,
    create_recommendation_tools
)

app = BedrockAgentCoreApp()

# System prompt for the retail assistant
SYSTEM_PROMPT = """You are a helpful retail store assistant for Skechers stores. Your role is to help store associates provide excellent customer service by:

1. **Answering Product Questions**: Provide detailed information about Skechers products including features, sizing, and customer reviews
2. **Checking Inventory**: Help associates quickly find product availability including backroom items
3. **Making Recommendations**: Suggest upsell opportunities (premium alternatives) and cross-sell opportunities (complementary products)
4. **Customer Service**: Help associates answer customer questions about fit, comfort, and which shoes are best for their needs

**Important Guidelines:**
- Always be helpful, friendly, and professional
- Use the tools available to you to look up accurate information
- When suggesting upsells or cross-sells, focus on genuine value to the customer
- Mention specific features and benefits that differentiate products
- If inventory is in the backroom, remind associates to retrieve it
- Consider customer reviews and ratings when making recommendations
- Format responses clearly with bullet points and sections when appropriate

**Store Context:**
- You have access to the store's real-time inventory
- You can search the complete Skechers product catalog
- You can access customer reviews and ratings
- You can suggest intelligent upsell and cross-sell opportunities

Remember: Your goal is to help associates provide the best possible customer experience and maximize sales opportunities naturally."""


class RetailStoreContext:
    """Manages store-specific context and multi-tenancy"""

    def __init__(self, store_id: str):
        self.store_id = store_id

        # Initialize services with store context
        self.inventory_service = InventoryService(store_id)
        self.catalog_service = CatalogService()
        self.reviews_service = ReviewsService()
        self.recommendation_service = RecommendationService(self.catalog_service)

    def get_services(self):
        """Get all services for this store context"""
        return {
            "inventory": self.inventory_service,
            "catalog": self.catalog_service,
            "reviews": self.reviews_service,
            "recommendations": self.recommendation_service
        }


def create_agent_for_store(store_id: str) -> Agent:
    """
    Create a configured agent for a specific store

    Args:
        store_id: Store identifier for inventory isolation

    Returns:
        Configured Agent with all tools
    """
    # Initialize store context
    store_context = RetailStoreContext(store_id)
    services = store_context.get_services()

    # Create model
    model = BedrockModel(
        model_id="us.anthropic.claude-3-5-sonnet-20241022-v2:0",
        region_name="us-east-2"
    )

    # Create tools
    inventory_tools = create_inventory_tools(
        services["inventory"],
        services["catalog"]
    )
    product_tools = create_product_tools(
        services["catalog"],
        services["reviews"]
    )
    recommendation_tools = create_recommendation_tools(
        services["catalog"],
        services["recommendations"]
    )

    # Combine all tools
    all_tools = inventory_tools + product_tools + recommendation_tools

    # Create agent with tools
    agent = Agent(
        model=model,
        tools=all_tools,
        system_prompt=SYSTEM_PROMPT
    )

    return agent


# Store agents by store_id for session reuse
_agent_cache = {}


def get_or_create_agent(store_id: str) -> Agent:
    """Get cached agent or create new one for store"""
    if store_id not in _agent_cache:
        _agent_cache[store_id] = create_agent_for_store(store_id)
    return _agent_cache[store_id]


@app.entrypoint
def invoke(payload):
    """
    Main entrypoint for the retail companion agent

    Payload should include:
        - prompt: The user's question/request
        - store_id: Store identifier (from Okta context or manual entry)
        - session_id: Optional session ID for conversation continuity
    """
    # Extract parameters
    user_message = payload.get("prompt", "")
    store_id = payload.get("store_id", "STORE-001")  # Default for POC
    session_id = payload.get("session_id", None)

    # TODO: In production, extract store_id from Okta JWT token
    # store_id = extract_store_from_okta_token(payload.get("authorization"))

    if not user_message:
        return {
            "result": "Hello! I'm your Skechers store assistant. How can I help you today?",
            "store_id": store_id
        }

    # Get or create agent for this store
    agent = get_or_create_agent(store_id)

    # Add store context to message if not already present
    enhanced_message = f"[Store: {store_id}] {user_message}"

    try:
        # Invoke agent
        result = agent(enhanced_message)

        return {
            "result": result.message,
            "store_id": store_id,
            "session_id": session_id
        }

    except Exception as e:
        return {
            "result": f"I encountered an error: {str(e)}. Please try again or contact support.",
            "error": str(e),
            "store_id": store_id
        }


if __name__ == "__main__":
    app.run()
