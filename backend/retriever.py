import numpy as np
from vector_store import vector_store
# from embeddings import get_embedding  # Uncomment if using real embeddings

def cosine_similarity(vec1, vec2):
    """Compute cosine similarity between two vectors"""
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

def retrieve_top_chunks(query, top_k=3):
    """
    Retrieve top_k most relevant chunks for the query
    """
    # For simulation, create a random embedding
    query_emb = np.random.rand(1536)
    
    # If using real embeddings, uncomment:
    # query_emb = np.array(get_embedding(query))

    # Compute similarity with all chunks
    similarities = []
    for item in vector_store:
        sim = cosine_similarity(query_emb, item["embedding"])
        similarities.append((sim, item))

    # Sort by similarity descending
    similarities.sort(reverse=True, key=lambda x: x[0])

    # Return top_k chunks and their similarity scores
    top_chunks = [{"title": x[1]["title"], "chunk": x[1]["chunk"], "score": x[0]} for x in similarities[:top_k]]
    return top_chunks

# Test the retriever
if __name__ == "__main__":
    query = "How do I reset my password?"
    results = retrieve_top_chunks(query, top_k=3)
    for i, r in enumerate(results):
        print(f"Chunk {i+1} ({r['score']:.2f}): {r['chunk']}")
        