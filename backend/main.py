from fastapi import FastAPI
from pydantic import BaseModel
from backend.rag_engine import ask_llm
from fastapi.middleware.cors import CORSMiddleware

# Create FastAPI app
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "RAG Assistant is running"}

@app.post("/ask")
def ask_question(query: Query):

    answer = ask_llm(query.question)

    return {
        "question": query.question,
        "answer": answer
    }