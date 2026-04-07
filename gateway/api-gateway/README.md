# API Gateway

Production-ready FastAPI API Gateway for a mental health chatbot platform.

## Features

- FastAPI 0.115+
- JWT authentication
- Anonymous sessions
- Consent policy
- Structured JSON logging
- Request ID middleware
- Rate limiting with Redis fallback to in-memory
- Local file upload/download
- Downstream client simulation with HTTP fallback
- Unit and integration tests

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run tests

```bash
pytest
```

## Export OpenAPI

The repository already contains `openapi/api-gateway-openapi.json`. To regenerate:

```bash
python -m app.main
```
