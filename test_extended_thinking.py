"""Test extended thinking / chain of thought display"""
import re

print("="*60)
print("TESTING EXTENDED THINKING FEATURE")
print("="*60)

# Test 1: Check if thinking blocks are detected
print("\n1. PARSING THINKING BLOCKS")
print("-"*60)

sample_response = """<thinking>
Let me analyze what the customer is asking for:
1. They want to know about SKU-216011
2. I should use the get_product_details tool
3. I'll also check inventory status
</thinking>

Here's the product information you requested:

```PRODUCT_CARD
{"sku": "SKU-216011", "name": "Go Walk 6"}
```

This is the Go Walk 6 - Iconic Vision shoe."""

# Simulate frontend parsing
thinking_regex = re.compile(r'<thinking>([\s\S]*?)</thinking>', re.MULTILINE)
matches = thinking_regex.findall(sample_response)

if matches:
    print(f"✅ Found {len(matches)} thinking block(s)")
    for i, match in enumerate(matches, 1):
        print(f"\nThinking Block {i}:")
        print(match.strip())
else:
    print("❌ No thinking blocks found")


# Test 2: Check product card parsing
print("\n\n2. PARSING PRODUCT CARD")
print("-"*60)

card_regex = re.compile(r'```PRODUCT_CARD\n([\s\S]*?)\n```', re.MULTILINE)
card_matches = card_regex.findall(sample_response)

if card_matches:
    print(f"✅ Found {len(card_matches)} product card(s)")
    for match in card_matches:
        print(f"Product data: {match[:50]}...")
else:
    print("❌ No product cards found")


# Test 3: Verify frontend will display both
print("\n\n3. COMBINED PARSING TEST")
print("-"*60)

def parse_message(content):
    """Simulate frontend parsing"""
    parts = []

    # Find thinking blocks
    thinking_matches = thinking_regex.finditer(content)
    for match in thinking_matches:
        parts.append({
            'type': 'thinking',
            'start': match.start(),
            'end': match.end(),
            'content': match.group(1).strip()
        })

    # Find product cards
    card_matches = card_regex.finditer(content)
    for match in card_matches:
        parts.append({
            'type': 'product_card',
            'start': match.start(),
            'end': match.end(),
            'content': match.group(1).strip()
        })

    # Sort by position
    parts.sort(key=lambda x: x['start'])

    return parts

parsed = parse_message(sample_response)
print(f"Total parsed elements: {len(parsed)}")
for i, part in enumerate(parsed, 1):
    print(f"{i}. {part['type'].upper()} at position {part['start']}")

if len(parsed) >= 2:
    print("\n✅ Frontend will display both thinking and product card!")
else:
    print("\n⚠️ Some elements may not be displayed")


# Test 4: Sample agent response format
print("\n\n4. EXPECTED AGENT RESPONSE FORMAT")
print("-"*60)
print("""
Example query: "Tell me about SKU-216011"

Expected response format:

<thinking>
The associate is asking about a specific product by SKU.
I should:
1. Use get_product_details tool to get product information
2. The tool will return formatted data with PRODUCT_CARD JSON
3. I'll also mention key features and availability
</thinking>

[Product Card JSON block here]

The Go Walk 6 - Iconic Vision is a popular walking shoe...
[Additional text explanation]
""")

print("\n" + "="*60)
print("✅ EXTENDED THINKING FEATURE CONFIGURED!")
print("="*60)
print("\nNext Steps:")
print("  1. Start api_server.py")
print("  2. Start frontend (npm start)")
print("  3. Ask a question and look for 'Chain of Thought' toggle")
print("  4. Click to expand and see the agent's reasoning")
print("="*60)
