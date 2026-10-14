import numpy as np

# 1. Our vocabulary
vocabulary = {"I": 0, "love": 1, "enjoy": 2, "coding": 3, "programming": 4, "hate": 5}

# 2. Number of tokens and embedding dimensions
vocab_size = len(vocabulary)
embedding_dim = 3

# 3. Create an embedding matrix
np.random.seed(42)

E = np.random.randn(vocab_size, embedding_dim)

print("Embedding matrix:")
print(E)

# 4. Convert text into token IDs
sentence = ["I", "love", "coding"]

token_ids = [vocabulary[word] for word in sentence]

print("\nToken IDs:")
print(token_ids)

# 5. Look up embeddings
sentence_embeddings = E[token_ids]

print("\nSentence embeddings:")
print(sentence_embeddings)

print("\nEmbedding shape:")
print(sentence_embeddings.shape)
