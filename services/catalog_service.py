"""Catalog service - Mock implementation for POC, interface for Compass/Catalog API"""
from typing import List, Optional
from models.product import Product


class CatalogService:
    """
    Mock implementation for POC
    TODO: Replace with actual Catalog API (on Compass) integration
    """

    def __init__(self):
        self._mock_catalog = self._generate_mock_catalog()

    def _generate_mock_catalog(self) -> List[Product]:
        """Generate realistic Skechers product catalog"""
        return [
            Product(
                sku="SKU-216011",
                name="Go Walk 6 - Iconic Vision",
                category="Walking",
                subcategory="Women's",
                price=75.00,
                description="Ultra-lightweight walking shoe with Air-Cooled Goga Mat insole and athletic mesh upper",
                colors=["Navy/Grey", "Black/Pink", "Grey/White"],
                sizes=["6", "7", "8", "9", "10", "11"],
                features=[
                    "Air-Cooled Goga Mat insole",
                    "ULTRA GO cushioning",
                    "High-rebound cushioning",
                    "Machine washable"
                ],
                style_number="216011",
                collection="Go Walk",
                image_url="https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop"
            ),
            Product(
                sku="SKU-220185",
                name="Max Cushioning Elite",
                category="Running",
                subcategory="Men's",
                price=95.00,
                description="Maximum cushioning running shoe with ULTRA GO cushioning and Air-Cooled Goga Mat comfort insole",
                colors=["Black/White", "Navy/Blue", "Grey/Orange"],
                sizes=["8", "9", "10", "11", "12", "13"],
                features=[
                    "ULTRA GO cushioning platform",
                    "Air-Cooled Goga Mat insole",
                    "Engineered mesh upper",
                    "Responsive cushioning"
                ],
                style_number="220185",
                collection="Max Cushioning",
                image_url="https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=400&h=400&fit=crop"
            ),
            Product(
                sku="SKU-11930",
                name="D'Lites - Biggest Fan",
                category="Lifestyle",
                subcategory="Women's",
                price=85.00,
                description="Iconic chunky sneaker with smooth leather and synthetic upper, featuring a cushioned comfort insole",
                colors=["White/Silver", "Black/White", "Navy/Pink"],
                sizes=["5", "6", "7", "8", "9", "10"],
                features=[
                    "Shock-absorbing midsole",
                    "Flexible rubber traction outsole",
                    "Padded collar and tongue",
                    "Classic chunky style"
                ],
                style_number="11930",
                collection="D'Lites",
                image_url="https://images.unsplash.com/photo-1460353581641-37baddab0fa2?w=400&h=400&fit=crop"
            ),
            Product(
                sku="SKU-76576",
                name="Work: Sure Track - Trickel",
                category="Work",
                subcategory="Women's",
                price=65.00,
                description="Slip-resistant work shoe with relaxed fit design and Memory Foam insole for all-day comfort",
                colors=["Black", "Brown"],
                sizes=["6", "7", "8", "9", "10", "11"],
                features=[
                    "Slip-resistant outsole",
                    "Memory Foam cushioned insole",
                    "Electrical hazard safe",
                    "Relaxed Fit design"
                ],
                style_number="76576",
                collection="Work",
                image_url="https://images.unsplash.com/photo-1603808033192-082d6919d3e1?w=400&h=400&fit=crop"
            ),
            Product(
                sku="SKU-232043",
                name="Arch Fit - Motley",
                category="Casual",
                subcategory="Men's",
                price=90.00,
                description="Podiatrist-certified arch support sneaker with premium leather upper and removable cushioned insole",
                colors=["Black", "Brown", "Navy"],
                sizes=["8", "9", "10", "11", "12", "13"],
                features=[
                    "Podiatrist-certified arch support",
                    "Removable cushioned insole",
                    "Durable leather upper",
                    "Shock-absorbing midsole"
                ],
                style_number="232043",
                collection="Arch Fit",
                image_url="https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=400&h=400&fit=crop"
            ),
            Product(
                sku="SKU-149057",
                name="Summits - Quick Getaway",
                category="Athletic",
                subcategory="Women's",
                price=70.00,
                description="Sporty slip-on sneaker with mesh upper and Air-Cooled Memory Foam insole for lightweight comfort",
                colors=["Black/Multi", "Grey/Coral", "Navy/Aqua"],
                sizes=["6", "7", "8", "9", "10"],
                features=[
                    "Slip-on design",
                    "Air-Cooled Memory Foam insole",
                    "Lightweight flexible outsole",
                    "Athletic mesh upper"
                ],
                style_number="149057",
                collection="Summits",
                image_url="https://images.unsplash.com/photo-1600185365483-26d7a4cc7519?w=400&h=400&fit=crop"
            ),
        ]

    def get_product(self, sku: str) -> Optional[Product]:
        """Get product details by SKU"""
        for product in self._mock_catalog:
            if product.sku == sku:
                return product
        return None

    def search_products(self, query: str) -> List[Product]:
        """
        Search products by name, category, or features

        Args:
            query: Search term

        Returns:
            List of matching products
        """
        query_lower = query.lower()
        results = []

        for product in self._mock_catalog:
            # Search in name, category, subcategory, description, features
            if (query_lower in product.name.lower() or
                query_lower in product.category.lower() or
                query_lower in product.subcategory.lower() or
                query_lower in product.description.lower() or
                any(query_lower in feature.lower() for feature in product.features)):
                results.append(product)

        return results

    def get_products_by_category(self, category: str) -> List[Product]:
        """Get all products in a category"""
        return [p for p in self._mock_catalog if p.category.lower() == category.lower()]

    def get_products_by_collection(self, collection: str) -> List[Product]:
        """Get all products in a collection"""
        return [p for p in self._mock_catalog
                if p.collection and p.collection.lower() == collection.lower()]


# TODO: Real Catalog API integration
# class CompassCatalogService(CatalogService):
#     """Real implementation using Catalog API on Compass"""
#
#     def __init__(self, api_key: str, base_url: str):
#         self.api_key = api_key
#         self.base_url = base_url
#
#     def get_product(self, sku: str) -> Optional[Product]:
#         # Call Catalog API
#         # GET {base_url}/products/{sku}
#         pass
#
#     def search_products(self, query: str) -> List[Product]:
#         # Call Catalog API search
#         # GET {base_url}/products/search?q={query}
#         pass
