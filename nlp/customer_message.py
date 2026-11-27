
# # =====================================
# # SAREES BY SIVA AI
# # - NLP PROJECT
# # =====================================

# # Customer message
# customer_message = """
# I need a lightweight red silk saree!!
# for a wedding under 5000 rupees.
# """

# # Display original message
# print("CUSTOMER MESSAGE")
# print(customer_message)

# # Check message type
# print("\nMESSAGE TYPE")
# print(type(customer_message))

# # Check message length
# print("\nMESSAGE LENGTH")
# print(len(customer_message))


# import re

# customer_message = """
#   I NEED a RED silk saree!!!
#   for a Wedding under 5000 rupees.
# """

# def clean_text(text):
#     # Convert text to lowercase
#     text = text.lower()

#     # Remove punctuation and special characters
#     text = re.sub(r"[^\w\s]", "", text)

#     # Remove extra spaces and newlines
#     text = re.sub(r"\s+", " ", text)

#     # Remove spaces at the beginning and end
#     text = text.strip()

#     return text


# cleaned_message = clean_text(customer_message)

# print("ORIGINAL MESSAGE:")
# print(customer_message)

# print("\nCLEANED MESSAGE:")
# print(cleaned_message)

# import re

# text = "Hello!!! I need a RED saree @ 5000."

# cleaned = re.sub(r"[^\w\s]", "", text)

# print(cleaned)

# # TOKENIZATION

# tokens = cleaned_message.split()

# print("\nTOKENS:")
# print(tokens)

# print("\nNUMBER OF TOKENS:")
# print(len(tokens))

# cleaned_message = "i need a red silk saree"

# tokens = cleaned_message.split()

# print(type(cleaned_message))  # str
# print(type(tokens))           # list


# # STOP WORD REMOVAL

# stop_words = ["i", "a", "for", "the", "is"]

# filtered_tokens = [
#     word for word in tokens
#     if word not in stop_words
# ]

# print("\nFILTERED TOKENS:")
# print(filtered_tokens)


# from nltk.stem import PorterStemmer

# # Create a stemmer object
# stemmer = PorterStemmer()

# words = ["playing", "played", "studies", "running", "dresses"]

# # Apply stemming to every word
# stemmed_words = [stemmer.stem(word) for word in words]

# print("ORIGINAL WORDS:")
# print(words)

# print("\nSTEMMED WORDS:")
# print(stemmed_words)


# import nltk
# from nltk.stem import WordNetLemmatizer

# # Download dictionary data required by WordNet
# nltk.download("wordnet")
# nltk.download("omw-1.4")

# lemmatizer = WordNetLemmatizer()

# words = ["studies", "cars", "playing", "running"]

# lemmatized_words = [
#     lemmatizer.lemmatize(word)
#     for word in words
# ]

# print("ORIGINAL WORDS:")
# print(words)

# print("\nLEMMATIZED WORDS:")
# print(lemmatized_words)



# from sklearn.feature_extraction.text import CountVectorizer

# # Customer messages
# messages = [
#     "I want red silk saree",
#     "I want blue cotton saree",
#     "I want red cotton saree"
# ]

# # Create BoW vectorizer
# vectorizer = CountVectorizer()

# # Learn vocabulary and convert text into numbers
# bow_matrix = vectorizer.fit_transform(messages)

# # Display vocabulary
# print("VOCABULARY:")
# print(vectorizer.get_feature_names_out())

# # Display numerical representation
# print("\nBAG OF WORDS MATRIX:")
# print(bow_matrix.toarray())



# from sklearn.feature_extraction.text import TfidfVectorizer

# messages = [
#     "I want red silk saree",
#     "I want blue cotton saree",
#     "I want red cotton saree"
# ]

# # Create TF-IDF vectorizer
# vectorizer = TfidfVectorizer()

# # Learn vocabulary and calculate TF-IDF values
# tfidf_matrix = vectorizer.fit_transform(messages)

# # Display vocabulary
# print("VOCABULARY:")
# print(vectorizer.get_feature_names_out())

# # Display numerical representation
# print("\nTF-IDF MATRIX:")
# print(tfidf_matrix.toarray())



# from sentence_transformers import SentenceTransformer

# # Load a pretrained embedding model
# model = SentenceTransformer("all-MiniLM-L6-v2")

# messages = [
#     "I want a red silk saree",
#     "I am looking for a traditional red sari",
#     "I want to buy a mobile phone"
# ]

# # Convert sentences into embeddings
# embeddings = model.encode(messages)

# print("EMBEDDING SHAPE:")
# print(embeddings.shape)

# print("\nFIRST SENTENCE EMBEDDING:")
# print(embeddings[0])


from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

# Our product catalogue
products = [
    "Red silk saree for wedding occasions",
    "Blue cotton saree for daily wear",
    "Designer Kanjivaram wedding saree",
    "Casual kurti collection"
]

# Customer search query
customer_query = "I need traditional clothing for a wedding"

# Generate product embeddings
product_embeddings = model.encode(products)

# Generate customer query embedding
query_embedding = model.encode([customer_query])

# Calculate similarity
scores = cosine_similarity(
    query_embedding,
    product_embeddings
)[0]

# Rank products by similarity
ranked_products = sorted(
    zip(products, scores),
    key=lambda item: item[1],
    reverse=True
)

print("\nCUSTOMER QUERY:")
print(customer_query)

print("\nRECOMMENDED PRODUCTS:")

for product, score in ranked_products:
    print(f"{product} -> {score:.4f}")






