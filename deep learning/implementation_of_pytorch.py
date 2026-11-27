
import torch

# =====================================
# STAGE 1: CREATE CUSTOMER DATASET
# =====================================

# Three features per customer:
# 1. Time spent viewing products
# 2. Previous purchases
# 3. Number of products viewed

X = torch.tensor([
    [2.0, 0.0, 1.0],
    [8.0, 3.0, 7.0],
    [3.0, 1.0, 2.0],
    [9.0, 4.0, 8.0],
    [7.0, 2.0, 6.0],
    [1.0, 0.0, 1.0],
    [6.0, 3.0, 5.0],
    [2.0, 1.0, 2.0],
    [8.0, 2.0, 7.0],
    [4.0, 1.0, 3.0]
], dtype=torch.float32)


# Expected outputs (labels)
# 1 = Purchased
# 0 = Not purchased

y = torch.tensor([
    [0.0],
    [1.0],
    [0.0],
    [1.0],
    [1.0],
    [0.0],
    [1.0],
    [0.0],
    [1.0],
    [0.0]
], dtype=torch.float32)


# =====================================
# STAGE 2: UNDERSTAND THE DATA
# =====================================

print("Customer Features:")
print(X)

print("\nCustomer Labels:")
print(y)

print("\nDataset Shape:", X.shape)
print("Labels Shape:", y.shape)

print("\nNumber of Customers:", X.shape[0])
print("Number of Features:", X.shape[1])

# =====================================
# STAGE 2: TRAIN / TEST SPLIT
# =====================================

from torch.utils.data import random_split, DataLoader, TensorDataset

# Combine input features and labels
dataset = TensorDataset(X, y)

# Split dataset: 80% training, 20% testing
train_size = 8
test_size = 2

train_dataset, test_dataset = random_split(
    dataset,
    [train_size, test_size],
    generator=torch.Generator().manual_seed(42)
)

# Create data loaders
train_loader = DataLoader(
    train_dataset,
    batch_size=4,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=2,
    shuffle=False
)

print("\nTraining samples:", len(train_dataset))
print("Testing samples:", len(test_dataset))

# Display one training batch
for features, labels in train_loader:
    print("\nTraining batch features:")
    print(features)

    print("\nTraining batch labels:")
    print(labels)

    print("\nBatch feature shape:", features.shape)
    print("Batch label shape:", labels.shape)

    break


# =====================================
# STAGE 3: BUILD NEURAL NETWORK
# =====================================

import torch.nn as nn


class PurchasePredictor(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(

            # Input: 3 features
            # Hidden layer: 8 neurons
            nn.Linear(3, 8),

            # Activation function
            nn.ReLU(),

            # Hidden layer to output
            # Output: 1 neuron
            nn.Linear(8, 1)
        )

    def forward(self, x):

        return self.network(x)


# Create model
model = PurchasePredictor()

# Display model architecture
print("\nNeural Network Architecture:")
print(model)

# Check trainable parameters
print("\nModel Parameters:")

for name, parameter in model.named_parameters():
    print(name, parameter.shape)


# Test model with one customer

sample = torch.tensor([[8.0, 3.0, 7.0]])

output = model(sample)

print("\nModel Output:")
print(output)

print("\nOutput Shape:")
print(output.shape)


# =====================================
# STAGE 4: TRAIN THE NEURAL NETWORK
# =====================================

# Loss function
criterion = nn.BCEWithLogitsLoss()

# Optimizer
optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)

# Number of training rounds
epochs = 100

print("\nStarting Model Training...\n")

for epoch in range(epochs):

    # Training mode
    model.train()

    total_loss = 0

    # Process batches
    for features, labels in train_loader:

        # 1. Clear previous gradients
        optimizer.zero_grad()

        # 2. Forward propagation
        predictions = model(features)

        # 3. Calculate loss
        loss = criterion(predictions, labels)

        # 4. Backpropagation
        loss.backward()

        # 5. Update weights
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    if (epoch + 1) % 10 == 0:
        print(
            f"Epoch [{epoch + 1}/{epochs}], "
            f"Loss: {average_loss:.4f}"
        )

print("\nTraining Completed!")



# =====================================
# STAGE 5: EVALUATE MODEL
# =====================================

model.eval()

correct = 0
total = 0

print("\nModel Evaluation:\n")

with torch.no_grad():

    for features, labels in test_loader:

        # Generate predictions
        logits = model(features)

        # Convert logits to probabilities
        probabilities = torch.sigmoid(logits)

        # Convert probabilities into 0 or 1
        predicted = (probabilities >= 0.5).float()

        # Count correct predictions
        correct += (predicted == labels).sum().item()

        total += labels.size(0)

        print("Actual:", labels.flatten().tolist())
        print("Predicted:", predicted.flatten().tolist())
        print("Probabilities:", probabilities.flatten().tolist())
        print("-------------------------")

# Calculate accuracy
accuracy = (correct / total) * 100

print(f"Correct predictions: {correct}/{total}")
print(f"Test Accuracy: {accuracy:.2f}%")


# =====================================
# STAGE 6: NEW CUSTOMER PREDICTION
# =====================================

new_customer = torch.tensor([
    [8.0, 3.0, 7.0]
])

model.eval()

with torch.no_grad():

    logits = model(new_customer)

    probability = torch.sigmoid(logits)

    prediction = (probability >= 0.5).int()

print("\nNew Customer Prediction")

print("Purchase Probability:", probability.item())

if prediction.item() == 1:
    print("Result: Customer is likely to purchase")
else:
    print("Result: Customer is unlikely to purchase")

