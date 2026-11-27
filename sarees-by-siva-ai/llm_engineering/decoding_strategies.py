import numpy as np

tokens = ["Sure", "Absolutely", "We", "Here", "No"]

probabilities = np.array([
    0.40,
    0.30,
    0.15,
    0.10,
    0.05
])

print("Tokens:", tokens)
print("Probabilities:", probabilities)
print("Total:", probabilities.sum())

def greedy_decoding(tokens, probabilities):

    best_index = np.argmax(probabilities)

    return tokens[best_index]


result = greedy_decoding(tokens, probabilities)

print("Greedy:", result)

def random_sampling(tokens, probabilities):

    selected_token = np.random.choice(
        tokens,
        p=probabilities
    )

    return selected_token


for i in range(5):

    result = random_sampling(tokens, probabilities)

    print("Sampling:", result)



def top_k_sampling(tokens, probabilities, k=2):

    # Find indexes of the K highest probabilities
    top_indices = np.argsort(probabilities)[-k:]

    # Get selected tokens
    selected_tokens = [tokens[i] for i in top_indices]

    # Get their probabilities
    selected_probs = probabilities[top_indices]

    # Normalize probabilities
    selected_probs = selected_probs / selected_probs.sum()
    print("Eligible tokens:", selected_tokens)
    print("Normalized probabilities:", selected_probs)
 
    # Randomly select one token
    result = np.random.choice(
        selected_tokens,
        p=selected_probs
    )

    return result

    selected_tokens = [tokens[i] for i in top_indices]


print("Top-K:", top_k_sampling(tokens, probabilities, k=3))

def top_p_sampling(tokens, probabilities, p=0.75):

    # Sort probabilities from highest to lowest
    sorted_indices = np.argsort(probabilities)[::-1]

    selected_indices = []
    cumulative_probability = 0

    # Keep selecting until cumulative probability reaches p
    for index in sorted_indices:

        selected_indices.append(index)

        cumulative_probability += probabilities[index]

        if cumulative_probability >= p:
            break

    # Extract selected tokens and probabilities
    selected_tokens = [tokens[i] for i in selected_indices]

    selected_probs = probabilities[selected_indices]

    # Normalize probabilities
    selected_probs = selected_probs / selected_probs.sum()

    # Randomly select a token
    result = np.random.choice(
        selected_tokens,
        p=selected_probs
    )

    return result


print("Top-P:", top_p_sampling(tokens, probabilities, p=0.85))