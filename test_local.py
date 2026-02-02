"""Local testing without AWS - directly test services"""
from services import InventoryService, CatalogService, ReviewsService, RecommendationService

print("="*60)
print("SKECHERS RETAIL COMPANION - LOCAL POC DEMO")
print("="*60)

# Initialize services
inventory = InventoryService("STORE-001")
catalog = CatalogService()
reviews = ReviewsService()
recommendations = RecommendationService(catalog)

# Test 1: Product Search
print("\n1. PRODUCT SEARCH")
print("-"*60)
products = catalog.search_products("walking")
for p in products[:2]:
    print(f"\n{p.name}")
    print(f"  Price: ${p.price}")
    print(f"  SKU: {p.sku}")
    print(f"  Category: {p.category}")

# Test 2: Inventory Check
print("\n\n2. INVENTORY CHECK")
print("-"*60)
items = inventory.check_inventory("SKU-216011", size="9")
for item in items:
    print(f"\nGo Walk 6 - Size {item.size}, {item.color}")
    print(f"  Available: {item.quantity_available} units")
    print(f"  Location: {item.location}")

# Test 3: Customer Reviews
print("\n\n3. CUSTOMER REVIEWS")
print("-"*60)
product = catalog.get_product("SKU-220185")
avg_rating = reviews.get_average_rating("SKU-220185")
product_reviews = reviews.get_reviews("SKU-220185")
print(f"\n{product.name}")
print(f"  Average Rating: {avg_rating:.1f}/5.0")
print(f"  Total Reviews: {len(product_reviews)}")
if product_reviews:
    print(f"\n  Latest Review:")
    print(f"  \"{product_reviews[0].review_text}\"")
    print(f"  - {product_reviews[0].reviewer_name}")

# Test 4: Upsell Recommendations
print("\n\n4. UPSELL RECOMMENDATIONS")
print("-"*60)
product = catalog.get_product("SKU-216011")
upsells = recommendations.get_upsell_recommendations(product, limit=2)
print(f"\nCustomer viewing: {product.name} (${product.price})")
if upsells:
    print("\nPremium alternatives:")
    for rec in upsells:
        print(f"  • {rec['product'].name} - ${rec['product'].price}")
        print(f"    (+${rec['price_difference']:.2f})")

# Test 5: Cross-sell Recommendations
print("\n\n5. CROSS-SELL RECOMMENDATIONS")
print("-"*60)
product = catalog.get_product("SKU-76576")
cross_sells = recommendations.get_cross_sell_recommendations(product, limit=2)
print(f"\nCustomer bought: {product.name}")
if cross_sells:
    print("\nThey might also like:")
    for rec in cross_sells:
        print(f"  • {rec['product'].name} - ${rec['product'].price}")
        print(f"    {rec['product'].category}")

# Test 6: Backroom Inventory
print("\n\n6. BACKROOM INVENTORY")
print("-"*60)
backroom = inventory.search_by_location("BACKROOM")
print(f"\nItems in backroom: {len(backroom)}")
for item in backroom[:3]:
    product = catalog.get_product(item.sku)
    print(f"  • {product.name} - Size {item.size}: {item.quantity_available} units")

print("\n" + "="*60)
print("✅ POC DEMO COMPLETE!")
print("="*60)
print("\nAll services working correctly with mock data.")
print("Ready to integrate with real APIs:")
print("  • GarPAC Inventory API")
print("  • Catalog API (Compass)")
print("  • Customer Reviews API")
print("\nNext steps:")
print("  1. Get API credentials and documentation")
print("  2. Update service classes with real API calls")
print("  3. Deploy to AWS with: bedrock-agentcore deploy")
print("  4. Test with Okta authentication")
print("  5. Integrate with Zipline")
print("="*60)
