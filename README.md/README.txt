# Vector Database Semantic Search using ChromaDB

## Overview
This project implements a semantic search system using vector embeddings and a vector database. Instead of keyword search, semantic search finds documents based on meaning.

## How It Works
1. Convert documents into embeddings
2. Store embeddings in vector database
3. Convert user query into embedding
4. Perform similarity search
5. Return most relevant documents

## Architecture
User Query → Embedding Model → Vector DB → Similarity Search → Results

## Tech Stack
- Python
- FastAPI
- HuggingFace Embeddings
- ChromaDB (Vector Database)
- LangChain
- Sentence Transformers
- Docker
- AWS

## API Endpoints
| Endpoint | Method | Description |
|---------|--------|-------------|
| / | GET | Check API |
| /search | POST | Semantic search |

## Example Request
POST /search
{
  "query": "What is RAG?"
}

## Example Response
{
  "query": "What is RAG?",
  "results": ["RAG combines retrieval and generation."],
  "search_type": "Semantic Search"
}

## Use Cases
- Document Search
- Knowledge Base Retrieval
- Recommendation Systems
- Chatbot Retrieval Systems
- Enterprise Search

## Future Improvements
- Use Pinecone / Weaviate
- Hybrid search
- RAG integration
- Deploy on AWS

## Author
Madhan Sivakumar