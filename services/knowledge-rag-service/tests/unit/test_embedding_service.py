from app.providers.embeddings.local_embedding_provider import LocalEmbeddingProvider
from app.services.embedding_service import EmbeddingService


def test_embedding_service_returns_vectors():
    service = EmbeddingService(provider=LocalEmbeddingProvider(vector_size=8))
    vectors = service.embed_texts(['hello', 'world'])
    assert len(vectors) == 2
    assert len(vectors[0]) == 8
