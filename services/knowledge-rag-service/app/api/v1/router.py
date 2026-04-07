from fastapi import APIRouter

from app.api.v1.endpoints import collections, documents, health, indexing, rerank, retrieval

api_router = APIRouter()
api_router.include_router(health.router, prefix='/health', tags=['health'])
api_router.include_router(collections.router, prefix='/collections', tags=['collections'])
api_router.include_router(documents.router, prefix='/documents', tags=['documents'])
api_router.include_router(indexing.router, prefix='/indexing', tags=['indexing'])
api_router.include_router(retrieval.router, prefix='/retrieval', tags=['retrieval'])
api_router.include_router(rerank.router, prefix='/rerank', tags=['rerank'])
