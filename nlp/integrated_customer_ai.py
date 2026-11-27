
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# STEP 1: Training data

messages = [
    "Where is my order?",
    "Track my parcel",
    "Has my shipment arrived?",
    "I want to buy a saree",
    "Show me red silk sarees",
    "I need a cotton saree",
    "I want to return my order",
    "How can I get a refund?",
    "I want to exchange this saree",
    "What is the price?",
    "How much does this saree cost?",
    "Tell me the saree price"
]

labels = [
    "ORDER_TRACKING",
    "ORDER_TRACKING",
    "ORDER_TRACKING",
    "PRODUCT_ENQUIRY",
    "PRODUCT_ENQUIRY",
    "PRODUCT_ENQUIRY",
    "RETURN_REQUEST",
    "RETURN_REQUEST",
    "RETURN_REQUEST",
    "PRICE_ENQUIRY",
    "PRICE_ENQUIRY",
    "PRICE_ENQUIRY"
]


# STEP 2: Train ML classifier

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(messages)

model = LogisticRegression(max_iter=1000)
model.fit(X, labels)


# STEP 3: Preprocessing

def preprocess_text(message):
    return message.lower().strip()


# STEP 4: Entity extraction

def extract_entities(message):

    options = {
        "product": ["saree", "kurti", "dress"],
        "color": ["red", "blue", "green", "black"],
        "fabric": ["silk", "cotton", "linen"],
        "occasion": ["wedding", "party", "festival"],
        "weight": ["lightweight", "heavyweight"]
    }

    entities = {}

    for category, values in options.items():

        for value in values:

            if value in message:
                entities[category] = value
                break

    numbers = re.findall(r"\d+", message)

    if numbers:
        entities["budget"] = int(numbers[0])

    return entities


# STEP 5: Complete customer understanding

def understand_customer(message):

    cleaned_message = preprocess_text(message)

    message_vector = vectorizer.transform(
        [cleaned_message]
    )

    intent = model.predict(message_vector)[0]

    entities = extract_entities(cleaned_message)

    return {
        "original_message": message,
        "intent": intent,
        "entities": entities
    }


# STEP 6: Test

customer_message = "Where is my parcel?"


result = understand_customer(customer_message)

print("\nCUSTOMER AI RESULT:")
print(result)
