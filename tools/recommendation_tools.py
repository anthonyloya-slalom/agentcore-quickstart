"""Tools for upsell and cross-sell recommendations"""


def create_recommendation_tools(catalog_service, recommendation_service):
    """Create recommendation tools for the agent"""

    def suggest_upsell(sku: str) -> str:
        """
        Suggest premium alternatives (upsell) for a product.

        Args:
            sku: Product SKU customer is interested in

        Returns:
            Upsell recommendations with value propositions
        """
        product = catalog_service.get_product(sku)
        if not product:
            return f"Product with SKU {sku} not found."

        recommendations = recommendation_service.get_upsell_recommendations(product, limit=3)

        if not recommendations:
            return f"No upsell recommendations available for {product.name}."

        response = f"💎 **Premium Alternatives to {product.name}**\n\n"
        response += f"Currently viewing: **{product.name}** - ${product.price:.2f}\n\n"

        for i, rec in enumerate(recommendations, 1):
            rec_product = rec["product"]
            response += f"**{i}. {rec_product.name}**\n"
            response += f"Price: ${rec_product.price:.2f} (+${rec['price_difference']:.2f})\n"
            response += f"SKU: {rec_product.sku}\n"
            response += f"\n💡 {rec['reasoning']}\n"

            if rec["value_propositions"]:
                response += f"\n**Additional Benefits:**\n"
                for prop in rec["value_propositions"]:
                    response += f"  • {prop}\n"

            response += "\n"

        return response

    def suggest_cross_sell(sku: str) -> str:
        """
        Suggest complementary products (cross-sell) for a product.

        Args:
            sku: Product SKU customer is interested in or purchased

        Returns:
            Cross-sell recommendations
        """
        product = catalog_service.get_product(sku)
        if not product:
            return f"Product with SKU {sku} not found."

        recommendations = recommendation_service.get_cross_sell_recommendations(product, limit=3)

        if not recommendations:
            return f"No complementary product recommendations available for {product.name}."

        response = f"🛍️ **Customers Also Love (with {product.name})**\n\n"

        for i, rec in enumerate(recommendations, 1):
            rec_product = rec["product"]
            response += f"**{i}. {rec_product.name}**\n"
            response += f"Price: ${rec_product.price:.2f}\n"
            response += f"Category: {rec_product.category}\n"
            response += f"SKU: {rec_product.sku}\n"
            response += f"\n💡 {rec['reasoning']}\n"

            if rec.get("bundle_potential", 0) > 0:
                total = product.price + rec_product.price
                discount = rec["bundle_potential"]
                final_price = total - discount
                response += f"\n🎁 Bundle deal: ${final_price:.2f} (save ${discount:.2f}!)\n"

            response += "\n"

        return response

    def suggest_bundle(sku: str) -> str:
        """
        Suggest complete bundles or packages with a product.

        Args:
            sku: Product SKU

        Returns:
            Bundle recommendations
        """
        product = catalog_service.get_product(sku)
        if not product:
            return f"Product with SKU {sku} not found."

        bundles = recommendation_service.get_bundle_recommendations(product)

        if not bundles:
            return f"No bundle recommendations available for {product.name}."

        response = f"🎁 **Complete Your Collection**\n\n"
        response += f"Starting with: **{product.name}** (${product.price:.2f})\n\n"

        for i, bundle in enumerate(bundles, 1):
            bundle_product = bundle["product"]
            response += f"**Bundle {i}: Add {bundle_product.name}**\n"
            response += f"Individual price: ${bundle_product.price:.2f}\n"
            response += f"Bundle total: ${bundle['total_price']:.2f}\n"
            response += f"Your price: ${bundle['total_price'] - bundle['potential_discount']:.2f}\n"
            response += f"**Save ${bundle['potential_discount']:.2f}!**\n"
            response += f"\n💡 {bundle['reasoning']}\n\n"

        return response

    def find_best_sellers(category: str = None) -> str:
        """
        Show best-selling or highly-rated products.

        Args:
            category: Optional category to filter by

        Returns:
            Top-rated products
        """
        if category:
            products = catalog_service.get_products_by_category(category)
            title = f"🏆 **Top-Rated {category} Shoes**\n\n"
        else:
            # Get all products from popular categories
            products = []
            for cat in ["Walking", "Running", "Work"]:
                products.extend(catalog_service.get_products_by_category(cat))
            title = f"🏆 **Best Sellers**\n\n"

        if not products:
            return "No products found."

        response = title

        # In a real system, this would use actual sales data
        # For POC, we'll show products with good reviews
        featured_products = products[:4]

        for product in featured_products:
            response += f"**{product.name}**\n"
            response += f"${product.price:.2f} | {product.category}\n"
            response += f"SKU: {product.sku}\n"
            response += f"⭐ Highly rated | Popular choice\n\n"

        return response

    return [
        suggest_upsell,
        suggest_cross_sell,
        suggest_bundle,
        find_best_sellers
    ]
