
import torch
from transformers import AutoTokenizer, AutoModel

# ---------------------------------
# STEP 1: Load pretrained tokenizer
# ---------------------------------

model_name = "distilbert-base-uncased"

tokenizer = AutoTokenizer.from_pretrained(model_name)

# ---------------------------------
# STEP 2: Load pretrained Transformer
# ---------------------------------

model = AutoModel.from_pretrained(model_name)

# We are performing inference, not training
model.eval()

# ---------------------------------
# STEP 3: Customer message
# ---------------------------------

message = "I need a beautiful red silk saree for a wedding."

# ---------------------------------
# STEP 4: Tokenize the message
# ---------------------------------

inputs = tokenizer(
    message,
    return_tensors="pt",
    padding=True,
    truncation=True
)

print("\nINPUT IDS:")
print(inputs["input_ids"])

print("\nATTENTION MASK:")
print(inputs["attention_mask"])

# ---------------------------------
# STEP 5: Pass input through Transformer
# ---------------------------------

with torch.no_grad():

    outputs = model(**inputs)

# ---------------------------------
# STEP 6: Extract contextual token vectors
# ---------------------------------

token_vectors = outputs.last_hidden_state

print("\nTOKEN VECTOR SHAPE:")
print(token_vectors.shape)

# ---------------------------------
# STEP 7: Generate sentence vector
# using mean pooling
# ---------------------------------

attention_mask = inputs["attention_mask"]

mask = attention_mask.unsqueeze(-1).float()

sum_vectors = (token_vectors * mask).sum(dim=1)

token_counts = mask.sum(dim=1).clamp(min=1)

sentence_vector = sum_vectors / token_counts

print("\nSENTENCE VECTOR SHAPE:")
print(sentence_vector.shape)

print("\nFIRST 10 VALUES:")
print(sentence_vector[0][:10])

print("\nTRANSFORMER PROCESSING COMPLETED!")



# ---------------------------------
# STEP 8: Compare two customer messages
# ---------------------------------

messages = [
    "I want a traditional silk saree for a wedding.",
    "I need a beautiful Kanjivaram saree for marriage."
]

# Tokenize both messages together
batch_inputs = tokenizer(
    messages,
    padding=True,
    truncation=True,
    return_tensors="pt"
)

# Generate contextual representations
with torch.no_grad():
    batch_outputs = model(**batch_inputs)

# Extract token vectors
batch_vectors = batch_outputs.last_hidden_state

# Mean pooling while ignoring padding
mask = batch_inputs["attention_mask"].unsqueeze(-1).float()

sum_vectors = (batch_vectors * mask).sum(dim=1)

counts = mask.sum(dim=1).clamp(min=1)

sentence_vectors = sum_vectors / counts

# Normalize vectors before cosine comparison
sentence_vectors = torch.nn.functional.normalize(
    sentence_vectors,
    p=2,
    dim=1
)

# Calculate cosine similarity
similarity = torch.matmul(
    sentence_vectors[0],
    sentence_vectors[1]
)

print("\nBATCH VECTOR SHAPE:")
print(sentence_vectors.shape)

print("\nCOSINE SIMILARITY:")
print(similarity.item())


