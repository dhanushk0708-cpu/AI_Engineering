
# SAREES BY SIVA AI
# DAY 5 - CUSTOMER UNDERSTANDING PIPELINE

import re


def preprocess_text(message):
    return message.lower().strip()


def classify_intent(message):

    if "order" in message or "tracking" in message:
        return "ORDER_TRACKING"

    elif "return" in message or "refund" in message:
        return "RETURN_REQUEST"

    elif "price" in message or "cost" in message:
        return "PRICE_ENQUIRY"

    elif "buy" in message or "want" in message:
        return "PRODUCT_ENQUIRY"

    return "GENERAL_MESSAGE"


def extract_entities(message):

    entity_options = {
        "product": ["saree", "kurti", "dress"],
        "color": ["red", "blue", "green", "black"],
        "fabric": ["silk", "cotton", "linen"],
        "occasion": ["wedding", "party", "festival"],
        "weight": ["lightweight", "heavyweight"]
    }

    extracted_data = {}

    for category, options in entity_options.items():

        for option in options:

            if option in message:
                extracted_data[category] = option
                break

    numbers = re.findall(r"\d+", message)

    if numbers:
        extracted_data["budget"] = int(numbers[0])

    return extracted_data


def understand_customer(message):

    cleaned_message = preprocess_text(message)

    intent = classify_intent(cleaned_message)

    entities = extract_entities(cleaned_message)

    result = {
        "original_message": message,
        "intent": intent,
        "entities": entities
    }

    return result


# Test our pipeline

customer_message = (
    "I need a lightweight red silk saree "
    "for a wedding under 5000 rupees"
)

result = understand_customer(customer_message)

print("\nCUSTOMER UNDERSTANDING RESULT:")
print(result)
