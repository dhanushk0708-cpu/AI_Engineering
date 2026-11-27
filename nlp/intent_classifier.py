
# SAREES BY SIVA AI
# DAY 5 - TEXT CLASSIFICATION

def classify_intent(message):

    message = message.lower()

    if "order" in message or "tracking" in message:
        return "ORDER_TRACKING"

    elif "return" in message or "refund" in message:
        return "RETURN_REQUEST"

    elif "price" in message or "cost" in message:
        return "PRICE_ENQUIRY"

    elif "buy" in message or "want" in message:
        return "PRODUCT_ENQUIRY"

    else:
        return "GENERAL_MESSAGE"


# Test customer messages

messages = [
    "I want to buy a red silk saree",
    "Where is my order?",
    "I want to return my saree",
    "What is the price of this saree?",
    "Thank you"
]

for message in messages:

    intent = classify_intent(message)

    print("\nCustomer:", message)
    print("Intent:", intent)


# SAREES BY SIVA AI
# DAY 5 - NAMED ENTITY RECOGNITION

customer_message = """
I need a lightweight red silk saree
for a wedding under 5000.
"""

# Example entity dictionary
entities = {
    "red": "COLOR",
    "silk": "FABRIC",
    "saree": "PRODUCT",
    "wedding": "OCCASION",
    "lightweight": "WEIGHT"
}

message = customer_message.lower()

print("CUSTOMER MESSAGE:")
print(customer_message)

print("\nEXTRACTED ENTITIES:")

for word, category in entities.items():

    if word in message:
        print(word, "->", category)

# SAREES BY SIVA AI
# DAY 5 - STRUCTURED ENTITY EXTRACTION

customer_message = """
I need a lightweight red silk saree
for a wedding under 5000.
"""

message = customer_message.lower()

# Entity dictionary
entity_options = {
    "product": ["saree", "kurti", "dress"],
    "color": ["red", "blue", "green", "black"],
    "fabric": ["silk", "cotton", "linen"],
    "occasion": ["wedding", "party", "festival"],
    "weight": ["lightweight", "heavyweight"]
}

# Store extracted information
extracted_data = {}

# Extract entities
for category, options in entity_options.items():

    for option in options:

        if option in message:
            extracted_data[category] = option
            break

print("CUSTOMER MESSAGE:")
print(customer_message)


print("\nEXTRACTED DATA:")
print(extracted_data)


import re

# Customer message
customer_message = """
I need a lightweight red silk saree
for a wedding under 5000 rupees.
"""

message = customer_message.lower()

# Extract number
numbers = re.findall(r"\d+", message)

# Store budget
if numbers:
    extracted_data["budget"] = int(numbers[0])

print("\nFINAL CUSTOMER REQUIREMENTS:")
print(extracted_data)

