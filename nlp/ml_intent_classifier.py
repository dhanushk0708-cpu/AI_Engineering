
# SAREES BY SIVA AI
# DAY 5 - ML TEXT CLASSIFICATION

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Training messages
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

# Corresponding labels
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

# Convert text into numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(messages)

# Train classifier
model = LogisticRegression(max_iter=1000)
model.fit(X, labels)

# Test with new messages
test_messages = [
    "Where is my parcel?",
    "I need a blue silk saree",
    "Can I exchange my product?",
    "How much should I pay?"
]

# Transform test messages
test_vectors = vectorizer.transform(test_messages)

# Predict intent
predictions = model.predict(test_vectors)

print("\nML CLASSIFICATION RESULTS:")

for message, prediction in zip(test_messages, predictions):
    print("\nCustomer:", message)
    print("Predicted intent:", prediction)
