from app.providers.embeddings.base import EmbeddingProvider
from app.providers.embeddings.local_embedding_provider import LocalEmbeddingProvider


class APIEmbeddingProvider(EmbeddingProvider):
    def __init__(self, vector_size: int = 16):
        self._fallback = LocalEmbeddingProvider(vector_size=vector_size)

    def embed(self, texts: list[str]) -> list[list[float]]:
        return self._fallback.embed(texts)
