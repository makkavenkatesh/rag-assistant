import json
import numpy as np
from chunker import chunk_text

# Load documents
with open("backend/docs.json") as f:
    docs = json.load(f)

# Store all embeddings in memory
vector_store = []

for doc in docs:
    title = doc["title"]
    content = doc["content"]
    chunks = chunk_text(content, max_tokens=50)  # Chunk size

    for chunk in chunks:
        # Simulated embedding (random vector of length 1536)
        emb = np.random.rand(1536)
        vector_store.append({
            "title": title,
            "chunk": chunk,
            "embedding": emb
        })

print(f"Stored {len(vector_store)} chunks in simulated vector store.")