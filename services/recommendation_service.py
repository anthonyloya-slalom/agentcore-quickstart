"""Recommendation service for upsell and cross-sell opportunities"""
from typing import List, Dict, Optional
from models.product import Product


class RecommendationService:
    """
    Service for generating upsell and cross-sell recommendations
    Uses product catalog, category relationships, and business rules
    """

    def __init__(self, catalog_service):
        self.catalog_service = catalog_service
        # Define cross-sell relationships
        self._cross_sell_rules = self._define_cross_sell_rules()
        # Define upsell relationships (same category, higher price)
        self._upsell_categories = {
            "Walking": ["Running", "Athletic"],
            "Casual": ["Lifestyle", "Athletic"],
            "Work": ["Work"],  # Upsell within same category
        }

    def _define_cross_sell_rules(self) -> Dict[str, List[str]]:
        """
        Define product categories that pair well together
        In production, this could be data-driven based on purchase patterns
        """
        return {
            "Walking": ["Casual", "Athletic"],
            "Running": ["Athletic", "Casual"],
            "Lifestyle": ["Casual", "Athletic"],
            "Work": ["Casual"],  # Suggest casual shoes for off-work
            "Casual": ["Lifestyle", "Walking"],
            "Athletic": ["Running", "Walking"],
        }

    def get_upsell_recommendations(self, product: Product, limit: int = 3) -> List[Dict]:
        """
        Get upsell recommendations for a product
        Suggests similar products at a higher price point

        Args:
            product: Current product customer is viewing
            limit: Maximum number of recommendations

        Returns:
            List of recommended products with reasoning
        """
        recommendations = []

        # Find products in upsell categories
        target_categories = self._upsell_categories.get(product.category, [product.category])

        for category in target_categories:
            category_products = self.catalog_service.get_products_by_category(category)

            for candidate in category_products:
                # Skip the same product
                if candidate.sku == product.sku:
                    continue

                # Only suggest more expensive items for upsell
                if candidate.price > product.price:
                    # Calculate value proposition
                    price_diff = candidate.price - product.price
                    value_props = self._identify_upsell_value(product, candidate)

                    recommendations.append({
                        "product": candidate,
                        "type": "upsell",
                        "price_difference": price_diff,
                        "reasoning": self._generate_upsell_pitch(product, candidate, value_props),
                        "value_propositions": value_props
                    })

        # Sort by price difference (suggest closest price points first)
        recommendations.sort(key=lambda x: x["price_difference"])

        return recommendations[:limit]

    def get_cross_sell_recommendations(self, product: Product, limit: int = 3) -> List[Dict]:
        """
        Get cross-sell recommendations for a product
        Suggests complementary products from different categories

        Args:
            product: Current product customer is viewing
            limit: Maximum number of recommendations

        Returns:
            List of recommended products with reasoning
        """
        recommendations = []

        # Find complementary categories
        complementary_categories = self._cross_sell_rules.get(product.category, [])

        for category in complementary_categories:
            category_products = self.catalog_service.get_products_by_category(category)

            for candidate in category_products:
                # Generate cross-sell reasoning
                reasoning = self._generate_cross_sell_pitch(product, candidate)

                recommendations.append({
                    "product": candidate,
                    "type": "cross_sell",
                    "reasoning": reasoning,
                    "bundle_potential": self._calculate_bundle_discount(product, candidate)
                })

        return recommendations[:limit]

    def get_bundle_recommendations(self, product: Product) -> List[Dict]:
        """
        Suggest complete outfits or bundles
        Example: Work shoes + casual shoes for different occasions
        """
        bundles = []

        # Find products from different use cases
        all_categories = ["Walking", "Running", "Work", "Casual", "Lifestyle"]
        current_category = product.category

        for category in all_categories:
            if category == current_category:
                continue

            products = self.catalog_service.get_products_by_category(category)
            if products:
                bundle_product = products[0]  # Get first product in category
                bundles.append({
                    "product": bundle_product,
                    "bundle_with": product,
                    "total_price": product.price + bundle_product.price,
                    "reasoning": f"Complete your collection: {product.category} shoes for {self._get_use_case(product.category)} and {category} shoes for {self._get_use_case(category)}",
                    "potential_discount": round((product.price + bundle_product.price) * 0.1, 2)  # 10% bundle discount
                })

        return bundles[:2]

    def _identify_upsell_value(self, current: Product, upsell: Product) -> List[str]:
        """Identify key value propositions for the upsell"""
        value_props = []

        # Check for premium features
        current_features = set(current.features)
        upsell_features = set(upsell.features)
        unique_features = upsell_features - current_features

        if unique_features:
            value_props.extend(list(unique_features)[:2])

        # Check for collection prestige
        if upsell.collection and upsell.collection != current.collection:
            value_props.append(f"{upsell.collection} collection - premium line")

        return value_props

    def _generate_upsell_pitch(self, current: Product, upsell: Product,
                               value_props: List[str]) -> str:
        """Generate compelling upsell pitch"""
        price_diff = upsell.price - current.price

        pitch = f"For just ${price_diff:.2f} more, you can upgrade to the {upsell.name}."

        if value_props:
            features_text = ", ".join(value_props[:2])
            pitch += f" It includes {features_text}."

        return pitch

    def _generate_cross_sell_pitch(self, product: Product, cross_sell: Product) -> str:
        """Generate compelling cross-sell pitch"""
        use_case_current = self._get_use_case(product.category)
        use_case_cross = self._get_use_case(cross_sell.category)

        return f"Customers who bought {product.category} shoes also love our {cross_sell.category} line. Perfect for {use_case_cross} while your {product.name} handles {use_case_current}."

    def _get_use_case(self, category: str) -> str:
        """Map category to use case"""
        use_cases = {
            "Walking": "daily walks and exercise",
            "Running": "running and intense workouts",
            "Work": "long work shifts",
            "Casual": "everyday wear",
            "Lifestyle": "style and comfort",
            "Athletic": "active lifestyle"
        }
        return use_cases.get(category, "various activities")

    def _calculate_bundle_discount(self, product1: Product, product2: Product) -> float:
        """Calculate potential bundle discount"""
        total = product1.price + product2.price
        discount_rate = 0.1  # 10% bundle discount
        return round(total * discount_rate, 2)
