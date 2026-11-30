import json

# Imagine this JSON came from an LLM

llm_response = """
{
    "color": "red",
    "fabric": "silk",
    "occasion": "wedding",
    "budget": 5000
}
"""

# Convert JSON into Python dictionary

customer_data = json.loads(llm_response)

# Extract individual values

color = customer_data["color"]
fabric = customer_data["fabric"]
occasion = customer_data["occasion"]
budget = customer_data["budget"]

print("Customer Requirements")

print("Color:", color)
print("Fabric:", fabric)
print("Occasion:", occasion)
print("Budget:", budget)

# Imagine using this information
# to search Shopify

if budget <= 5000:
    print("Searching products within budget...")