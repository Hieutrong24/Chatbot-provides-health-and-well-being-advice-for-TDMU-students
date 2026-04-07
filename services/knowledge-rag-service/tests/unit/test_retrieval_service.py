import pytest

from app.core.exceptions import BadRequestException
from app.providers.embeddings.local_embedding_provider import LocalEmbeddingProvider
from app.providers.reranker.local_reranker_provider import LocalRerankerProvider
from app.repositories.chunk_repository import ChunkRepository
from app.repositories.collection_repository import CollectionRepository
from app.services.citation_service import CitationService
from app.services.embedding_service import EmbeddingService
from app.services.hybrid_search_service import HybridSearchService
from app.services.rerank_service import RerankService
from app.services.retrieval_service import RetrievalService
from tests.conftest import FakeVectorStoreProvider, TestingSessionLocal


def build_service(db, provider):
    return RetrievalService(
        collection_repository=CollectionRepository(db),
        chunk_repository=ChunkRepository(db),
        embedding_service=EmbeddingService(LocalEmbeddingProvider(vector_size=8)),
        vectorstore_provider=provider,
        hybrid_search_service=HybridSearchService(),
        rerank_service=RerankService(LocalRerankerProvider()),
        citation_service=CitationService(),
        collection_prefix='rag_',
    )


def test_retrieval_service_returns_ranked_results():
    db = TestingSessionLocal()
    CollectionRepository(db).create(name='A', slug='a', description='x')
    db.commit()
    provider = FakeVectorStoreProvider()
    provider.ensure_collection('rag_a', 8)
    provider.upsert('rag_a', [{'id': 'c1', 'vector': [1.0] * 8, 'payload': {'document_id': 'd1', 'title': 'Doc', 'chunk_index': 0, 'content': 'stress hoc tap', 'source_uri': None}}])
    service = build_service(db, provider)
    results = service.retrieve(query='stress', collection_slug='a', top_k=3)
    assert len(results) == 1
    assert results[0]['citation']['chunk_id'] == 'c1'
    db.close()


def test_retrieval_service_rejects_invalid_top_k():
    db = TestingSessionLocal()
    CollectionRepository(db).create(name='B', slug='b', description='x')
    db.commit()
    service = build_service(db, FakeVectorStoreProvider())
    with pytest.raises(BadRequestException):
        service.retrieve(query='stress', collection_slug='b', top_k=0)
    db.close()
