from app.providers.embeddings.base import EmbeddingProvider


class LocalEmbeddingProvider(EmbeddingProvider):
    def __init__(self, vector_size: int = 16):
        self.vector_size = vector_size

    def _embed_one(self, text: str) -> list[float]:
        values = [0.0] * self.vector_size
        encoded = text.encode('utf-8')
        for index, byte in enumerate(encoded):
            values[index % self.vector_size] += byte / 255.0
        length = max(len(encoded), 1)
        return [round(value / length, 6) for value in values]

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [self._embed_one(text) for text in texts]
