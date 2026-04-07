from app.providers.embeddings.base import EmbeddingProvider


class EmbeddingService:
    def __init__(self, provider: EmbeddingProvider):
        self.provider = provider

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return self.provider.embed(texts)
