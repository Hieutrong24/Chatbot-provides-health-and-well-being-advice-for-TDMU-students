from app.services.retrieval_service import RetrievalService


class RetrievePipeline:
    def __init__(self, retrieval_service: RetrievalService):
        self.retrieval_service = retrieval_service

    def run(self, *, query: str, collection_slug: str, top_k: int):
        return self.retrieval_service.retrieve(query=query, collection_slug=collection_slug, top_k=top_k)
