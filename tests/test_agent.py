"""
Test suite for Skechers Retail Companion Agent

Run with: python tests/test_agent.py
"""
import sys
sys.path.insert(0, '..')

from retail_agent import create_agent_for_store


def test_inventory_check():
    """Test inventory lookup functionality"""
    print("\n" + "="*60)
    print("TEST 1: Check Inventory")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("Do we have Go Walk 6 in size 9?")

    print("\nQuery: 'Do we have Go Walk 6 in size 9?'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_product_search():
    """Test product search functionality"""
    print("\n" + "="*60)
    print("TEST 2: Product Search")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("Show me all work shoes we have")

    print("\nQuery: 'Show me all work shoes we have'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_reviews():
    """Test review lookup functionality"""
    print("\n" + "="*60)
    print("TEST 3: Customer Reviews")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("What do customers say about the D'Lites shoes?")

    print("\nQuery: 'What do customers say about the D'Lites shoes?'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_upsell():
    """Test upsell recommendations"""
    print("\n" + "="*60)
    print("TEST 4: Upsell Recommendations")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("Customer is looking at the Go Walk 6. Any premium alternatives?")

    print("\nQuery: 'Customer is looking at the Go Walk 6. Any premium alternatives?'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_cross_sell():
    """Test cross-sell recommendations"""
    print("\n" + "="*60)
    print("TEST 5: Cross-sell Recommendations")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("Customer bought work shoes. What else might they like?")

    print("\nQuery: 'Customer bought work shoes. What else might they like?'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_backroom_inventory():
    """Test backroom inventory check"""
    print("\n" + "="*60)
    print("TEST 6: Backroom Inventory")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("What items do we have in the backroom?")

    print("\nQuery: 'What items do we have in the backroom?'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_product_details():
    """Test detailed product information"""
    print("\n" + "="*60)
    print("TEST 7: Product Details")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("Tell me everything about SKU-220185")

    print("\nQuery: 'Tell me everything about SKU-220185'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_bundle_recommendation():
    """Test bundle recommendations"""
    print("\n" + "="*60)
    print("TEST 8: Bundle Recommendations")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent("Suggest a bundle deal with the Go Walk 6")

    print("\nQuery: 'Suggest a bundle deal with the Go Walk 6'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def test_conversational_flow():
    """Test multi-turn conversation"""
    print("\n" + "="*60)
    print("TEST 9: Conversational Flow")
    print("="*60)

    agent = create_agent_for_store("STORE-001")

    # Turn 1
    result1 = agent("I need shoes for a customer who works in a restaurant")
    print("\nTurn 1: 'I need shoes for a customer who works in a restaurant'")
    print("Response:", result1.message[:200] + "...")

    # Turn 2
    result2 = agent("Do we have those in size 8?")
    print("\nTurn 2: 'Do we have those in size 8?'")
    print("Response:", result2.message[:200] + "...")

    # Turn 3
    result3 = agent("What do customers say about them?")
    print("\nTurn 3: 'What do customers say about them?'")
    print("Response:", result3.message[:200] + "...")

    print("\n✓ Test completed")


def test_complex_query():
    """Test complex multi-part query"""
    print("\n" + "="*60)
    print("TEST 10: Complex Query")
    print("="*60)

    agent = create_agent_for_store("STORE-001")
    result = agent(
        "Customer wants running shoes under $100 with good arch support. "
        "Check what we have in stock, show me reviews, and suggest any upsells."
    )

    print("\nQuery: 'Customer wants running shoes under $100 with good arch support...'")
    print("\nResponse:")
    print(result.message)
    print("\n✓ Test completed")


def run_all_tests():
    """Run all tests"""
    print("\n" + "#"*60)
    print("# SKECHERS RETAIL COMPANION - TEST SUITE")
    print("#"*60)

    tests = [
        test_inventory_check,
        test_product_search,
        test_reviews,
        test_upsell,
        test_cross_sell,
        test_backroom_inventory,
        test_product_details,
        test_bundle_recommendation,
        test_conversational_flow,
        test_complex_query
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"\n✗ Test failed with error: {str(e)}")
            failed += 1

    print("\n" + "="*60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*60)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        # Run specific test
        test_name = sys.argv[1]
        test_func = globals().get(f"test_{test_name}")
        if test_func:
            test_func()
        else:
            print(f"Test '{test_name}' not found")
            print("Available tests:", [name[5:] for name in globals() if name.startswith("test_")])
    else:
        # Run all tests
        run_all_tests()
