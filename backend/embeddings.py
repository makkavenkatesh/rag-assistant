import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to get embedding for a given text
def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",  # small and fast
        input=text
    )
    return response.data[0].embedding

if __name__ == "__main__":
    emb = get_embedding("Hello world")
    print("Embedding length:", len(emb))
    print("First 5 values:", emb[:5])