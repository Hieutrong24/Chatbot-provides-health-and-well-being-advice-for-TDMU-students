from collections.abc import Generator

from fastapi import Depends, Request
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.providers.embeddings.local_embedding_provider import LocalEmbeddingProvider
from app.providers.reranker.local_reranker_provider import LocalRerankerProvider
from app.providers.vectorstore.qdrant_provider import QdrantVectorStoreProvider
from app.repositories.chunk_repository import ChunkRepository
from app.repositories.collection_repository import CollectionRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.indexing_job_repository import IndexingJobRepository
from app.services.chunking_service import ChunkingService
from app.services.citation_service import CitationService
from app.services.collection_service import CollectionService
from app.services.embedding_service import EmbeddingService
from app.services.hybrid_search_service import HybridSearchService
from app.services.ingestion_service import IngestionService
from app.services.parser_service import ParserService
from app.services.rerank_service import RerankService
from app.services.retrieval_service import RetrievalService
from app.pipelines.index_pipeline import IndexPipeline
from app.pipelines.retrieve_pipeline import RetrievePipeline


settings = get_settings()


def get_vectorstore_provider(request: Request):
    if hasattr(request.app.state, 'vectorstore_provider'):
        return request.app.state.vectorstore_provider
    return QdrantVectorStoreProvider(url=settings.qdrant_url, api_key=settings.qdrant_api_key)


def get_embedding_service(request: Request) -> EmbeddingService:
    provider = getattr(request.app.state, 'embedding_provider', None) or LocalEmbeddingProvider(vector_size=settings.vector_size)
    return EmbeddingService(provider=provider)


def get_rerank_service(request: Request) -> RerankService:
    provider = getattr(request.app.state, 'reranker_provider', None) or LocalRerankerProvider()
    return RerankService(provider=provider)


def get_collection_service(db: Session = Depends(get_db)) -> CollectionService:
    return CollectionService(repository=CollectionRepository(db))


def get_ingestion_service(db: Session = Depends(get_db)) -> IngestionService:
    return IngestionService(
        document_repository=DocumentRepository(db),
        collection_repository=CollectionRepository(db),
        parser_service=ParserService(),
    )


def get_index_pipeline(
    request: Request,
    db: Session = Depends(get_db),
    embedding_service: EmbeddingService = Depends(get_embedding_service),
):
    return IndexPipeline(
        document_repository=DocumentRepository(db),
        chunk_repository=ChunkRepository(db),
        indexing_job_repository=IndexingJobRepository(db),
        chunking_service=ChunkingService(),
        embedding_service=embedding_service,
        vectorstore_provider=get_vectorstore_provider(request),
        collection_prefix=settings.qdrant_collection_prefix,
        vector_size=settings.vector_size,
    )


def get_retrieve_pipeline(
    request: Request,
    db: Session = Depends(get_db),
    embedding_service: EmbeddingService = Depends(get_embedding_service),
    rerank_service: RerankService = Depends(get_rerank_service),
):
    retrieval_service = RetrievalService(
        collection_repository=CollectionRepository(db),
        chunk_repository=ChunkRepository(db),
        embedding_service=embedding_service,
        vectorstore_provider=get_vectorstore_provider(request),
        hybrid_search_service=HybridSearchService(),
        rerank_service=rerank_service,
        citation_service=CitationService(),
        collection_prefix=settings.qdrant_collection_prefix,
    )
    return RetrievePipeline(retrieval_service=retrieval_service)


def get_document_repository(db: Session = Depends(get_db)) -> DocumentRepository:
    return DocumentRepository(db)


def get_job_repository(db: Session = Depends(get_db)) -> IndexingJobRepository:
    return IndexingJobRepository(db)
