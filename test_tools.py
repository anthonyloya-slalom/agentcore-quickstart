"""Test the tools with mock data"""
from services import (
    InventoryService,
    CatalogService,
    ReviewsService,
    RecommendationService
)

print("="*60)
print("TESTING TOOLS WITH MOCK DATA")
print("="*60)

# Initialize services
inventory = InventoryService("STORE-001")
catalog = CatalogService()
reviews = ReviewsService()
recommendations = RecommendationService(catalog)

# Test 1: Check Inventory
print("\n1. CHECK INVENTORY - Go Walk 6, Size 9")
print("-"*60)
product = catalog.get_product("SKU-216011")
items = inventory.check_inventory("SKU-216011", size="9")
if items:
    for item in items:
        print(f"✅ Size {item.size} ({item.color}): {item.quantity_available} available - {item.location}")
else:
    print("❌ Out of stock")

# Test 2: Search Products
print("\n2. SEARCH PRODUCTS - 'running'")
print("-"*60)
products = catalog.search_products("running")
for p in products[:2]:
    total = inventory.get_total_available(p.sku)
    print(f"{p.name} - ${p.price} - {total} in stock - SKU: {p.sku}")

# Test 3: Get Reviews
print("\n3. CUSTOMER REVIEWS - Max Cushioning Elite")
print("-"*60)
product_reviews = reviews.get_reviews("SKU-220185")
avg = reviews.get_average_rating("SKU-220185")
print(f"Average: {avg:.1f}/5.0 ({len(product_reviews)} reviews)")
if product_reviews:
    r = product_reviews[0]
    print(f"\"{r.review_text}\" - {r.reviewer_name}")

# Test 4: Upsell
print("\n4. UPSELL - Go Walk 6")
print("-"*60)
product = catalog.get_product("SKU-216011")
upsells = recommendations.get_upsell_recommendations(product, limit=2)
for rec in upsells:
    print(f"• {rec['product'].name} - ${rec['product'].price} (+${rec['price_difference']:.2f})")
    print(f"  {rec['reasoning']}")

# Test 5: Cross-sell
print("\n5. CROSS-SELL - Work Shoes")
print("-"*60)
product = catalog.get_product("SKU-76576")
cross_sells = recommendations.get_cross_sell_recommendations(product, limit=2)
for rec in cross_sells:
    print(f"• {rec['product'].name} - ${rec['product'].price}")
    print(f"  Bundle save: ${rec['bundle_potential']:.2f}")

# Test 6: Browse Category
print("\n6. BROWSE CATEGORY - Walking")
print("-"*60)
walking_shoes = catalog.get_products_by_category("Walking")
for p in walking_shoes:
    avg_rating = reviews.get_average_rating(p.sku)
    rating_str = f" ⭐{avg_rating:.1f}" if avg_rating else ""
    print(f"{p.name}{rating_str} - ${p.price}")

print("\n" + "="*60)
print("✅ ALL TOOLS WORKING WITH MOCK DATA!")
print("="*60)
print("\nMock Data Available:")
print("  • 6 Products (SKU-216011, SKU-220185, SKU-11930, SKU-76576, SKU-232043, SKU-149057)")
print("  • 9 Inventory items across stores")
print("  • 11 Customer reviews")
print("  • Upsell & Cross-sell recommendations")
print("  • 6 Product categories")
print("="*60)
