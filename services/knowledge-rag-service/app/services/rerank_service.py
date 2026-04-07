from app.providers.reranker.base import RerankerProvider


class RerankService:
    def __init__(self, provider: RerankerProvider):
        self.provider = provider

    def rerank(self, query: str, items: list[dict]) -> list[dict]:
        return self.provider.rerank(query=query, items=items)
