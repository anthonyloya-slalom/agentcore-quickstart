"""Test the simplified retail agent with AI"""
from retail_agent_simple import agent

print("="*60)
print("TESTING SKECHERS AI AGENT")
print("="*60)

# Test 1: Simple inventory check
print("\n1. Testing inventory check...")
print("Query: 'Do we have Go Walk 6 in size 9?'")
result = agent("Do we have Go Walk 6 in size 9?")
print("\nResponse:")
print(result.message)

print("\n" + "="*60)
print("✅ Agent test complete!")
print("="*60)
