import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load knowledge file
def load_knowledge():

    with open("data/knowledge.txt", "r", encoding="utf-8") as file:
        data = file.read()

    return data


# Ask LLM using the knowledge
def ask_llm(question):

    context = load_knowledge()

    prompt = f"""
Use the following knowledge to answer the question.

Knowledge:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content