# knowledge-rag-service

FastAPI microservice for document collection management, ingestion, indexing, retrieval, reranking, and citation generation.

## Features
- Collection management
- Document ingestion and metadata persistence
- Basic text parsing and chunking
- Embedding abstraction
- Qdrant vector storage abstraction
- Retrieval and rerank pipeline
- Basic citation generation
- PostgreSQL-ready SQLAlchemy setup
- Unit and integration tests

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Test
```bash
pytest
```

## Environment
Copy `.env.example` to `.env` and update values.
