"""Simplified Skechers Retail Store Companion for POC Demo"""
from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent
from strands.models import BedrockModel
from strands.tools import tool
from typing import Optional, Literal

# Import services
from services import (
    InventoryService,
    CatalogService,
    ReviewsService,
    RecommendationService
)

app = BedrockAgentCoreApp()

# Enhanced system prompt with chain of thought
SYSTEM_PROMPT = """You are a helpful retail store assistant for Skechers stores. Help store associates by providing accurate product information, inventory checks, and smart recommendations.

**CRITICAL: When tools return special JSON blocks (```PRODUCT_CARD``` or ```PRODUCT_GRID```), you MUST include them in your response EXACTLY as they appear. These blocks are used by the UI to display product images and cards. Always copy them into your response verbatim.**

**Your capabilities:**
- Check real-time inventory (by SKU, size, color)
- Search product catalog by category or features
- Show customer reviews and ratings
- Suggest upsell opportunities (premium alternatives)
- Recommend cross-sell products (complementary items)
- Find items in backroom

**Response format:**
1. If a tool returns a ```PRODUCT_CARD``` or ```PRODUCT_GRID``` block, include it at the start of your response
2. Then add your helpful commentary about the product
3. Be concise but helpful
4. Use bullet points for clarity

**For inventory questions:**
- Always check actual availability
- Mention location (FLOOR or BACKROOM)
- Note if quantities are limited (< 3 units)

**For product recommendations:**
- Explain WHY the product is a good fit
- Mention key features that matter
- Include price and value proposition

**Example response format:**
```PRODUCT_CARD
{...product data...}
```

Here's information about the [product name]...

Think step-by-step and use the available tools to provide accurate information."""

# Initialize services (global for demo)
inventory_service = InventoryService("STORE-001")
catalog_service = CatalogService()
reviews_service = ReviewsService()
recommendation_service = RecommendationService(catalog_service)


# Helper function to format product as JSON for frontend display
def format_product_json(product, include_inventory=True):
    """Format product data as JSON string for frontend display"""
    import json

    data = {
        "sku": product.sku,
        "name": product.name,
        "price": product.price,
        "category": product.category,
        "subcategory": product.subcategory,
        "image_url": product.image_url,
        "colors": product.colors,
        "sizes": product.sizes,
        "features": product.features[:3] if product.features else [],
        "collection": product.collection
    }

    if include_inventory:
        total = inventory_service.get_total_available(product.sku)
        data["stock"] = total
        data["in_stock"] = total > 0

    avg_rating = reviews_service.get_average_rating(product.sku)
    if avg_rating:
        data["rating"] = round(avg_rating, 1)

    return data


# Tool 1: Inventory Check
@tool
def check_inventory(sku: str, size: Optional[str] = None, color: Optional[str] = None) -> str:
    """
    Check inventory availability for a product.

    Args:
        sku: Product SKU (e.g., "SKU-216011")
        size: Optional shoe size (e.g., "9", "10")
        color: Optional color variant (e.g., "Black", "Navy/Grey")

    Returns:
        Detailed inventory status with quantities and locations
    """
    product = catalog_service.get_product(sku)
    if not product:
        return f"❌ Product {sku} not found in catalog."

    items = inventory_service.check_inventory(sku, size, color)
    if not items:
        return f"❌ **{product.name}** (SKU: {sku}) is currently OUT OF STOCK."

    result = f"📦 **{product.name}** (SKU: {sku})\nPrice: ${product.price}\n\n**Inventory Status:**\n"

    total_available = 0
    for item in items:
        status = "✅" if item.quantity_available > 0 else "❌"
        result += f"{status} Size {item.size} ({item.color}): **{item.quantity_available} available** - Location: {item.location}\n"
        total_available += item.quantity_available

    if total_available > 0:
        result += f"\n💡 **Total: {total_available} units available**"
        backroom = [i for i in items if i.location == "BACKROOM"]
        if backroom:
            result += "\n⚠️ **Note:** Some units are in BACKROOM - need to retrieve"

    return result


# Tool 2: Search Products
@tool
def search_products(query: str) -> str:
    """
    Search for products by name, category, or features.

    Args:
        query: Search term (e.g., "running shoes", "arch support", "work")

    Returns:
        List of matching products with details
    """
    import json

    products = catalog_service.search_products(query)

    if not products:
        return f"No products found matching '{query}'. Try different terms like 'walking', 'running', 'work', 'casual', or specific features like 'arch support' or 'memory foam'."

    # Include JSON data for frontend grid rendering (max 8 products)
    products_data = [format_product_json(p) for p in products[:8]]
    result = f"```PRODUCT_GRID\n{json.dumps(products_data)}\n```\n\n"

    result += f"🔍 **Found {len(products)} products matching '{query}':**\n\n"

    for p in products[:5]:
        rating = reviews_service.get_average_rating(p.sku)
        rating_str = f" ⭐ {rating:.1f}/5.0" if rating else ""

        # Check inventory
        total = inventory_service.get_total_available(p.sku)
        stock = "✅ In Stock" if total > 0 else "❌ Out of Stock"

        result += f"**{p.name}**{rating_str}\n"
        result += f"${p.price} | {p.category} | {stock}\n"
        result += f"SKU: {p.sku}\n"
        result += f"Features: {', '.join(p.features[:2])}\n\n"

    return result


# Tool 3: Get Product Details
@tool
def get_product_details(sku: str) -> str:
    """
    Get detailed information about a specific product.

    Args:
        sku: Product SKU

    Returns:
        Complete product information including features and reviews
    """
    import json

    product = catalog_service.get_product(sku)
    if not product:
        return f"❌ Product {sku} not found."

    # Include JSON data for frontend rendering
    product_data = format_product_json(product)
    result = f"```PRODUCT_CARD\n{json.dumps(product_data)}\n```\n\n"

    result += f"📋 **{product.name}**\n\n"
    result += f"**SKU:** {sku}\n"
    result += f"**Price:** ${product.price}\n"
    result += f"**Category:** {product.category} - {product.subcategory}\n"

    if product.collection:
        result += f"**Collection:** {product.collection}\n"

    # Reviews
    avg_rating = reviews_service.get_average_rating(sku)
    reviews = reviews_service.get_reviews(sku)
    if avg_rating:
        result += f"\n⭐ **Rating:** {avg_rating:.1f}/5.0 ({len(reviews)} reviews)\n"

    # Fit info
    fit_summary = reviews_service.get_fit_summary(sku)
    if fit_summary:
        fit_rec = fit_summary["recommendation"].replace("_", " ").title()
        result += f"👟 **Fit:** {fit_rec}\n"

    result += f"\n**Description:**\n{product.description}\n"

    result += f"\n**Key Features:**\n"
    for feature in product.features:
        result += f"  • {feature}\n"

    result += f"\n**Available Colors:** {', '.join(product.colors)}\n"
    result += f"**Available Sizes:** {', '.join(product.sizes)}\n"

    # Inventory
    total = inventory_service.get_total_available(sku)
    if total > 0:
        result += f"\n📦 **In Stock:** {total} units available"
    else:
        result += f"\n❌ **Currently out of stock**"

    return result


# Tool 4: Get Reviews
@tool
def get_customer_reviews(sku: str, limit: int = 3) -> str:
    """
    Get customer reviews and ratings for a product.

    Args:
        sku: Product SKU
        limit: Maximum number of reviews to show (default 3)

    Returns:
        Customer reviews with ratings and fit feedback
    """
    product = catalog_service.get_product(sku)
    if not product:
        return f"❌ Product {sku} not found."

    reviews = reviews_service.get_reviews(sku)
    if not reviews:
        return f"No reviews yet for **{product.name}**."

    avg = reviews_service.get_average_rating(sku)
    fit_summary = reviews_service.get_fit_summary(sku)

    result = f"⭐ **Customer Reviews: {product.name}**\n\n"
    result += f"Average Rating: **{avg:.1f}/5.0** ({len(reviews)} reviews)\n"

    if fit_summary:
        fit_data = fit_summary["fit_percentages"]
        result += f"\n**Sizing Feedback:**\n"
        if fit_data.get("true_to_size", 0) > 0:
            result += f"  • True to size: {fit_data['true_to_size']}%\n"
        if fit_data.get("runs_small", 0) > 0:
            result += f"  • Runs small: {fit_data['runs_small']}%\n"
        if fit_data.get("runs_large", 0) > 0:
            result += f"  • Runs large: {fit_data['runs_large']}%\n"

    result += f"\n**Recent Reviews:**\n\n"

    for review in reviews[:limit]:
        stars = "⭐" * int(review.rating)
        result += f"{stars} **{review.rating}/5.0** - {review.reviewer_name}\n"
        result += f"\"{review.review_text}\"\n"
        if review.size_purchased:
            result += f"Size: {review.size_purchased}"
            if review.fit_feedback:
                result += f" | Fit: {review.fit_feedback.replace('_', ' ').title()}"
            result += "\n"
        result += f"Date: {review.date}\n\n"

    return result


# Tool 5: Upsell Recommendations
@tool
def suggest_upsell(sku: str) -> str:
    """
    Suggest premium alternatives (upsell opportunities).

    Args:
        sku: Product SKU customer is viewing

    Returns:
        Premium alternatives with value propositions
    """
    product = catalog_service.get_product(sku)
    if not product:
        return f"❌ Product {sku} not found."

    recs = recommendation_service.get_upsell_recommendations(product, limit=2)

    if not recs:
        return f"No premium alternatives available for **{product.name}**."

    result = f"💎 **Premium Alternatives to {product.name}** (${product.price})\n\n"

    for i, rec in enumerate(recs, 1):
        p = rec["product"]
        result += f"**{i}. {p.name}** - ${p.price} (+${rec['price_difference']:.2f})\n"
        result += f"SKU: {p.sku}\n"
        result += f"\n💡 {rec['reasoning']}\n"

        if rec["value_propositions"]:
            result += f"\n**Additional Benefits:**\n"
            for prop in rec["value_propositions"]:
                result += f"  • {prop}\n"

        # Check stock
        total = inventory_service.get_total_available(p.sku)
        if total > 0:
            result += f"📦 In Stock: {total} units\n"
        result += "\n"

    return result


# Tool 6: Cross-sell Recommendations
@tool
def suggest_cross_sell(sku: str) -> str:
    """
    Suggest complementary products (cross-sell opportunities).

    Args:
        sku: Product SKU

    Returns:
        Complementary products that pair well
    """
    product = catalog_service.get_product(sku)
    if not product:
        return f"❌ Product {sku} not found."

    recs = recommendation_service.get_cross_sell_recommendations(product, limit=2)

    if not recs:
        return f"No complementary products available for **{product.name}**."

    result = f"🛍️ **Pairs Well With {product.name}:**\n\n"

    for i, rec in enumerate(recs, 1):
        p = rec["product"]
        result += f"**{i}. {p.name}** - ${p.price}\n"
        result += f"Category: {p.category} | SKU: {p.sku}\n"
        result += f"\n💡 {rec['reasoning']}\n"

        if rec.get("bundle_potential", 0) > 0:
            total = product.price + p.price
            discount = rec["bundle_potential"]
            final_price = total - discount
            result += f"\n🎁 **Bundle Deal:** ${final_price:.2f} (save ${discount:.2f}!)\n"

        result += "\n"

    return result


# Tool 7: Browse by Category
@tool
def browse_category(category: Literal["Walking", "Running", "Work", "Casual", "Lifestyle", "Athletic"]) -> str:
    """
    Browse products by category.

    Args:
        category: One of: Walking, Running, Work, Casual, Lifestyle, Athletic

    Returns:
        Products in the specified category
    """
    import json

    products = catalog_service.get_products_by_category(category)

    if not products:
        return f"No products found in {category} category."

    # Include JSON data for frontend grid rendering (max 8 products)
    products_data = [format_product_json(p) for p in products[:8]]
    result = f"```PRODUCT_GRID\n{json.dumps(products_data)}\n```\n\n"

    result += f"👟 **{category} Shoes** ({len(products)} products)\n\n"

    for product in products:
        avg_rating = reviews_service.get_average_rating(product.sku)
        rating_str = f" ⭐ {avg_rating:.1f}/5" if avg_rating else ""

        total = inventory_service.get_total_available(product.sku)
        stock = f"✅ {total} in stock" if total > 0 else "❌ Out of stock"

        result += f"**{product.name}**{rating_str}\n"
        result += f"${product.price} | {stock}\n"
        result += f"SKU: {product.sku}\n\n"

    return result


# Create model (extended thinking not supported by BedrockModel in Strands)
model = BedrockModel(
    model_id="us.anthropic.claude-3-5-sonnet-20241022-v2:0",
    region_name="us-east-2"
)

# Create agent with all tools
agent = Agent(
    model=model,
    tools=[
        check_inventory,
        search_products,
        get_product_details,
        get_customer_reviews,
        suggest_upsell,
        suggest_cross_sell,
        browse_category
    ],
    system_prompt=SYSTEM_PROMPT
)


@app.entrypoint
def invoke(payload):
    """Main entrypoint for retail companion"""
    user_message = payload.get("prompt", "")
    store_id = payload.get("store_id", "STORE-001")
    session_id = payload.get("session_id", None)

    if not user_message:
        return {"result": "Hello! I'm your Skechers store assistant. How can I help?"}

    try:
        # Check if this is a product detail query and pre-fetch the JSON
        import re
        product_json_blocks = []

        # Check for SKU in the message
        sku_pattern = r'SKU-\d+'
        sku_matches = re.findall(sku_pattern, user_message, re.IGNORECASE)

        if sku_matches:
            # User is asking about a specific product
            # Call get_product_details directly to get the JSON
            sku = sku_matches[0].upper()
            tool_output = get_product_details(sku)
            # Extract JSON block from tool output
            json_match = re.search(r'```PRODUCT_CARD\n(.*?)\n```', tool_output, re.DOTALL)
            if json_match:
                product_json_blocks.append(f'```PRODUCT_CARD\n{json_match.group(1)}\n```')

        # Invoke agent - it will use chain of thought internally
        result = agent(user_message)

        # Extract text content from result.message
        message_obj = result.message

        # Try different ways to extract the text
        text_content = None

        # Method 1: Check if it's a string already
        if isinstance(message_obj, str):
            text_content = message_obj
        # Method 2: Check if it has a 'text' attribute
        elif hasattr(message_obj, 'text'):
            text_content = message_obj.text
        # Method 3: Check if it has 'content' attribute
        elif hasattr(message_obj, 'content'):
            content = message_obj.content
            if isinstance(content, str):
                text_content = content
            elif isinstance(content, list):
                # Extract text from content blocks
                text_parts = []
                for block in content:
                    if isinstance(block, dict) and 'text' in block:
                        text_parts.append(block['text'])
                    elif hasattr(block, 'text'):
                        text_parts.append(block.text)
                    elif isinstance(block, str):
                        text_parts.append(block)
                text_content = '\n'.join(text_parts) if text_parts else str(content)
        # Method 4: Check if it's a dict
        elif isinstance(message_obj, dict):
            if 'content' in message_obj:
                content = message_obj['content']
                if isinstance(content, list) and len(content) > 0:
                    if isinstance(content[0], dict) and 'text' in content[0]:
                        text_content = content[0]['text']
                    else:
                        text_content = str(content[0])
                elif isinstance(content, str):
                    text_content = content
            elif 'text' in message_obj:
                text_content = message_obj['text']

        # Fallback: convert to string
        if text_content is None:
            text_content = str(message_obj)

        # Prepend product JSON blocks if we found any
        if product_json_blocks:
            text_content = '\n\n'.join(product_json_blocks) + '\n\n' + text_content

        return {
            "result": text_content,
            "store_id": store_id,
            "session_id": session_id
        }

    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        print(f"Error in agent: {error_detail}")
        return {
            "result": f"I encountered an error: {str(e)}. Please try again.",
            "error": str(e),
            "store_id": store_id
        }


if __name__ == "__main__":
    app.run()
