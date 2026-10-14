import numpy as np

# ============================================================
# 1. Training data
# ============================================================

sentences = ["i love coding", "i hate cats"]

# Build vocabulary
words = sorted(set(word for sentence in sentences for word in sentence.split()))

word_to_id = {word: i for i, word in enumerate(words)}

id_to_word = {i: word for word, i in word_to_id.items()}

vocab_size = len(words)

print("Vocabulary:", word_to_id)


# ============================================================
# 2. Generate center-context training pairs
# ============================================================

pairs = []

for sentence in sentences:
    tokens = sentence.split()

    for i, center_word in enumerate(tokens):
        # Predict the immediate left neighbor
        if i > 0:
            pairs.append((word_to_id[center_word], word_to_id[tokens[i - 1]]))

        # Predict the immediate right neighbor
        if i < len(tokens) - 1:
            pairs.append((word_to_id[center_word], word_to_id[tokens[i + 1]]))

print("\nTraining pairs:")

for center, target in pairs:
    print(id_to_word[center], "->", id_to_word[target])


# ============================================================
# 3. Initialize parameters
# ============================================================

np.random.seed(42)

embedding_dim = 4

# Each row represents a token embedding.
E = np.random.randn(vocab_size, embedding_dim) * 0.1

# Maps embedding vectors to scores for each vocabulary word.
W = np.random.randn(embedding_dim, vocab_size) * 0.1

learning_rate = 0.05
epochs = 2000


# ============================================================
# 4. Softmax
# ============================================================


def softmax(logits):
    # Subtract maximum for numerical stability.
    exp_values = np.exp(logits - np.max(logits))
    return exp_values / np.sum(exp_values)


# ============================================================
# 5. Training loop
# ============================================================

for epoch in range(epochs):
    total_loss = 0.0

    # Shuffle examples each epoch.
    np.random.shuffle(pairs)

    for center_id, target_id in pairs:
        # ----------------------------------------------------
        # Forward pass
        # ----------------------------------------------------

        # Retrieve the center word's embedding.
        h = E[center_id].copy()

        # Calculate one score per vocabulary word.
        logits = h @ W

        # Convert scores into probabilities.
        probabilities = softmax(logits)

        # Cross-entropy loss for the correct target.
        loss = -np.log(probabilities[target_id] + 1e-12)

        total_loss += loss

        # ----------------------------------------------------
        # Backpropagation
        # ----------------------------------------------------

        # Gradient of softmax + cross-entropy.
        dlogits = probabilities.copy()
        dlogits[target_id] -= 1.0

        # Gradient for output weights.
        dW = np.outer(h, dlogits)

        # Calculate this BEFORE updating W.
        dh = W @ dlogits

        # ----------------------------------------------------
        # Gradient descent
        # ----------------------------------------------------

        W -= learning_rate * dW

        # Update only the embedding row used by this example.
        E[center_id] -= learning_rate * dh

    if epoch % 200 == 0:
        average_loss = total_loss / len(pairs)
        print(f"Epoch {epoch}, Loss: {average_loss:.4f}")


# ============================================================
# 6. Inspect the trained embeddings
# ============================================================

print("\nLearned embeddings:")

for word, token_id in word_to_id.items():
    print(f"{word:12s}", E[token_id])


# ============================================================
# 7. Predict neighboring words
# ============================================================


def predict_context(word):

    center_id = word_to_id[word]

    # Get its learned embedding.
    h = E[center_id]

    # Score the vocabulary.
    logits = h @ W

    # Convert scores into probabilities.
    probabilities = softmax(logits)

    ranked_ids = np.argsort(probabilities)[::-1]

    print(f"\nPredictions for '{word}':")

    for token_id in ranked_ids:
        print(f"{id_to_word[token_id]:12s}{probabilities[token_id]:.4f}")


predict_context("love")
predict_context("hate")
