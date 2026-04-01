from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import random

app = FastAPI(title="Vector Database Semantic Search API")

class SearchRequest(BaseModel):
    query: str

# Simulated document database
DOCUMENTS = [
    "Machine learning is a subset of AI.",
    "Vector databases store embeddings for semantic search.",
    "LangChain helps build LLM applications.",
    "RAG combines retrieval and generation.",
    "HuggingFace provides transformer models."
]

# Simulated semantic search
def semantic_search(query: str) -> List[str]:
    return random.sample(DOCUMENTS, 2)

@app.get("/")
def home():
    return {"message": "Vector Database Semantic Search Running"}

@app.post("/search")
def search(request: SearchRequest):
    results = semantic_search(request.query)

    return {
        "query": request.query,
        "results": results,
        "search_type": "Semantic Search",
        "vector_database": "ChromaDB"
    }