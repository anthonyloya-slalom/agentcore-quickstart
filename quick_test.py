"""Quick test script to demo the retail companion"""
from retail_agent import create_agent_for_store

# Create agent for store
agent = create_agent_for_store("STORE-001")

print("="*60)
print("SKECHERS RETAIL COMPANION - QUICK DEMO")
print("="*60)

# Test 1: Inventory check
print("\n1. Checking inventory...")
result = agent("Do we have Go Walk 6 in size 9?")
print(result.message)

# Test 2: Product recommendation
print("\n" + "="*60)
print("\n2. Getting product recommendations...")
result = agent("Customer is looking at the Go Walk 6. Show me upsell opportunities.")
print(result.message)

# Test 3: Reviews
print("\n" + "="*60)
print("\n3. Checking customer reviews...")
result = agent("What do customers say about work shoes?")
print(result.message)

print("\n" + "="*60)
print("Demo complete! Try your own queries by importing the agent:")
print("from retail_agent import create_agent_for_store")
print("agent = create_agent_for_store('STORE-001')")
print("result = agent('your question here')")
print("="*60)
