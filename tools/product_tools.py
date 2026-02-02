"""Tools for product search and information"""


def create_product_tools(catalog_service, reviews_service):
    """Create product-related tools for the agent"""

    def search_products(query: str) -> str:
        """
        Search for products by name, category, features, or description.

        Args:
            query: Search term (e.g., "walking shoes", "memory foam", "work")

        Returns:
            Formatted product search results
        """
        products = catalog_service.search_products(query)

        if not products:
            return f"No products found matching '{query}'. Try different keywords like 'walking', 'running', 'work', or 'casual'."

        response = f"🔍 Found {len(products)} product(s) matching '{query}':\n\n"

        for product in products[:5]:  # Limit to 5 results
            response += f"**{product.name}**\n"
            response += f"SKU: {product.sku} | Style: {product.style_number}\n"
            response += f"Price: ${product.price:.2f}\n"
            response += f"Category: {product.category} - {product.subcategory}\n"

            # Get rating if available
            avg_rating = reviews_service.get_average_rating(product.sku)
            if avg_rating:
                response += f"⭐ Rating: {avg_rating:.1f}/5.0\n"

            response += f"Colors: {', '.join(product.colors[:3])}"
            if len(product.colors) > 3:
                response += f" (+{len(product.colors) - 3} more)"
            response += f"\nSizes: {', '.join(product.sizes[:6])}"
            if len(product.sizes) > 6:
                response += f" (+{len(product.sizes) - 6} more)"
            response += "\n\n"

        return response

    def get_product_details(sku: str) -> str:
        """
        Get detailed information about a specific product.

        Args:
            sku: Product SKU

        Returns:
            Detailed product information
        """
        product = catalog_service.get_product(sku)

        if not product:
            return f"Product with SKU {sku} not found."

        response = f"📋 **{product.name}**\n\n"
        response += f"**SKU:** {product.sku}\n"
        response += f"**Style Number:** {product.style_number}\n"
        response += f"**Price:** ${product.price:.2f}\n"
        response += f"**Category:** {product.category} - {product.subcategory}\n"

        if product.collection:
            response += f"**Collection:** {product.collection}\n"

        # Get reviews
        avg_rating = reviews_service.get_average_rating(sku)
        reviews = reviews_service.get_reviews(sku)
        if avg_rating:
            response += f"\n⭐ **Rating:** {avg_rating:.1f}/5.0 ({len(reviews)} reviews)\n"

        # Fit information
        fit_summary = reviews_service.get_fit_summary(sku)
        if fit_summary:
            fit_rec = fit_summary["recommendation"].replace("_", " ").title()
            response += f"👟 **Fit:** {fit_rec}\n"

        response += f"\n**Description:**\n{product.description}\n"

        response += f"\n**Key Features:**\n"
        for feature in product.features:
            response += f"  • {feature}\n"

        response += f"\n**Available Colors:**\n"
        response += f"  {', '.join(product.colors)}\n"

        response += f"\n**Available Sizes:**\n"
        response += f"  {', '.join(product.sizes)}\n"

        return response

    def get_product_reviews(sku: str, limit: int = 3) -> str:
        """
        Get customer reviews for a product.

        Args:
            sku: Product SKU
            limit: Maximum number of reviews to show (default 3)

        Returns:
            Formatted customer reviews
        """
        product = catalog_service.get_product(sku)
        if not product:
            return f"Product with SKU {sku} not found."

        reviews = reviews_service.get_reviews(sku)
        if not reviews:
            return f"No reviews yet for {product.name}."

        avg_rating = reviews_service.get_average_rating(sku)
        fit_summary = reviews_service.get_fit_summary(sku)

        response = f"⭐ **Reviews for {product.name}**\n\n"
        response += f"Average Rating: {avg_rating:.1f}/5.0 ({len(reviews)} reviews)\n"

        if fit_summary:
            fit_data = fit_summary["fit_percentages"]
            response += f"\n**Fit Feedback:**\n"
            if fit_data.get("true_to_size", 0) > 0:
                response += f"  • True to size: {fit_data['true_to_size']}%\n"
            if fit_data.get("runs_small", 0) > 0:
                response += f"  • Runs small: {fit_data['runs_small']}%\n"
            if fit_data.get("runs_large", 0) > 0:
                response += f"  • Runs large: {fit_data['runs_large']}%\n"

        response += f"\n**Recent Reviews:**\n\n"

        # Show top reviews
        for review in reviews[:limit]:
            stars = "⭐" * int(review.rating)
            response += f"{stars} ({review.rating}/5.0) - {review.reviewer_name}\n"
            response += f"{review.review_text}\n"
            if review.size_purchased:
                response += f"Size purchased: {review.size_purchased}"
                if review.fit_feedback:
                    fit = review.fit_feedback.replace("_", " ").title()
                    response += f" | Fit: {fit}"
                response += "\n"
            response += f"Date: {review.date}\n\n"

        return response

    def browse_by_category(category: str) -> str:
        """
        Browse products by category.

        Args:
            category: Category name (Walking, Running, Work, Casual, Lifestyle, Athletic)

        Returns:
            Products in the specified category
        """
        products = catalog_service.get_products_by_category(category)

        if not products:
            available_categories = ["Walking", "Running", "Work", "Casual", "Lifestyle", "Athletic"]
            return f"No products found in category '{category}'. Available categories: {', '.join(available_categories)}"

        response = f"👟 **{category} Shoes**\n\n"

        for product in products:
            avg_rating = reviews_service.get_average_rating(product.sku)
            rating_str = f" ⭐{avg_rating:.1f}" if avg_rating else ""

            response += f"**{product.name}**{rating_str}\n"
            response += f"${product.price:.2f} | SKU: {product.sku}\n"
            response += f"{product.description[:80]}...\n\n"

        return response

    return [
        search_products,
        get_product_details,
        get_product_reviews,
        browse_by_category
    ]
