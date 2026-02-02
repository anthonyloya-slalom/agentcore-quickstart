"""Tools for inventory management and lookup"""
from typing import Optional


def create_inventory_tools(inventory_service, catalog_service):
    """Create inventory-related tools for the agent"""

    def check_inventory(sku: str, size: Optional[str] = None, color: Optional[str] = None) -> str:
        """
        Check inventory availability for a product.

        Args:
            sku: Product SKU to check
            size: Optional size to filter by
            color: Optional color to filter by

        Returns:
            Formatted inventory information
        """
        # Get product details
        product = catalog_service.get_product(sku)
        if not product:
            return f"Product with SKU {sku} not found in catalog."

        # Get inventory
        inventory_items = inventory_service.check_inventory(sku, size, color)

        if not inventory_items:
            return f"❌ {product.name} (SKU: {sku}) is currently OUT OF STOCK."

        # Format response
        response = f"📦 **{product.name}** (SKU: {sku})\n\n"

        # Group by size and color
        size_summary = {}
        for item in inventory_items:
            key = f"{item.size} - {item.color}"
            if key not in size_summary:
                size_summary[key] = {
                    "available": 0,
                    "on_hand": 0,
                    "locations": []
                }
            size_summary[key]["available"] += item.quantity_available
            size_summary[key]["on_hand"] += item.quantity_on_hand
            size_summary[key]["locations"].append(
                f"{item.location} ({item.quantity_available} available)"
            )

        response += "**Availability:**\n"
        for size_color, data in size_summary.items():
            status = "✅" if data["available"] > 0 else "⚠️"
            response += f"{status} Size {size_color}: {data['available']} available\n"
            for loc in data["locations"]:
                response += f"   - {loc}\n"

        # Add helpful notes
        total_available = sum(item.quantity_available for item in inventory_items)
        if total_available > 0:
            response += f"\n💡 Total available: {total_available} units"

            # Check if any items are in backroom
            backroom_items = [item for item in inventory_items if item.location == "BACKROOM"]
            if backroom_items:
                response += "\n⚠️ Note: Some items are in the BACKROOM - associates may need to retrieve them"

        return response

    def search_inventory_by_name(product_name: str) -> str:
        """
        Search for products by name and show their inventory status.

        Args:
            product_name: Product name or search term

        Returns:
            Formatted search results with inventory
        """
        # Search catalog
        products = catalog_service.search_products(product_name)

        if not products:
            return f"No products found matching '{product_name}'."

        response = f"🔍 Found {len(products)} product(s) matching '{product_name}':\n\n"

        for product in products[:5]:  # Limit to 5 results
            total_available = inventory_service.get_total_available(product.sku)
            status = "✅ IN STOCK" if total_available > 0 else "❌ OUT OF STOCK"

            response += f"**{product.name}** (SKU: {product.sku})\n"
            response += f"Status: {status}"
            if total_available > 0:
                response += f" - {total_available} units available"
            response += f"\nPrice: ${product.price:.2f}\n"
            response += f"Category: {product.category} - {product.subcategory}\n\n"

        return response

    def check_backroom_inventory() -> str:
        """
        Show all products currently in the backroom.

        Returns:
            List of backroom inventory items
        """
        backroom_items = inventory_service.search_by_location("BACKROOM")

        if not backroom_items:
            return "No items currently in the backroom."

        response = "🏪 **Backroom Inventory:**\n\n"

        # Group by SKU
        by_sku = {}
        for item in backroom_items:
            if item.sku not in by_sku:
                product = catalog_service.get_product(item.sku)
                by_sku[item.sku] = {
                    "product": product,
                    "items": []
                }
            by_sku[item.sku]["items"].append(item)

        for sku, data in by_sku.items():
            product = data["product"]
            response += f"**{product.name}** (SKU: {sku})\n"
            for item in data["items"]:
                response += f"  - Size {item.size}, {item.color}: {item.quantity_available} available\n"
            response += "\n"

        return response

    return [
        check_inventory,
        search_inventory_by_name,
        check_backroom_inventory
    ]
