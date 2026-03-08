# chunker.py
def chunk_text(text, max_tokens=300):
    """
    Split text into chunks of approximately max_tokens each.
    """
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(current_chunk) >= max_tokens:
            chunks.append(" ".join(current_chunk))
            current_chunk = []

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


# Test the chunker
if __name__ == "__main__":
    sample_text = "This is a sample document. " * 100  # Repeat to make it long
    chunks = chunk_text(sample_text, max_tokens=20)
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1} ({len(chunk.split())} words): {chunk[:50]}...")