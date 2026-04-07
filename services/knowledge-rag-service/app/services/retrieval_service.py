from app.core.exceptions import BadRequestException, NotFoundException
from app.providers.vectorstore.base import VectorStoreProvider
from app.repositories.collection_repository import CollectionRepository
from app.repositories.chunk_repository import ChunkRepository
from app.services.citation_service import CitationService
from app.services.embedding_service import EmbeddingService
from app.services.hybrid_search_service import HybridSearchService
from app.services.rerank_service import RerankService


class RetrievalService:
    def __init__(
        self,
        *,
        collection_repository: CollectionRepository,
        chunk_repository: ChunkRepository,
        embedding_service: EmbeddingService,
        vectorstore_provider: VectorStoreProvider,
        hybrid_search_service: HybridSearchService,
        rerank_service: RerankService,
        citation_service: CitationService,
        collection_prefix: str,
    ):
        self.collection_repository = collection_repository
        self.chunk_repository = chunk_repository
        self.embedding_service = embedding_service
        self.vectorstore_provider = vectorstore_provider
        self.hybrid_search_service = hybrid_search_service
        self.rerank_service = rerank_service
        self.citation_service = citation_service
        self.collection_prefix = collection_prefix

    def retrieve(self, *, query: str, collection_slug: str, top_k: int) -> list[dict]:
        if top_k <= 0:
            raise BadRequestException('top_k must be greater than 0', code='invalid_top_k')
        collection = self.collection_repository.get_by_slug(collection_slug)
        if collection is None:
            raise NotFoundException('Collection not found', code='collection_not_found')
        query_vector = self.embedding_service.embed_texts([query])[0]
        collection_name = f'{self.collection_prefix}{collection.slug}'
        vector_hits = self.vectorstore_provider.search(collection_name=collection_name, query_vector=query_vector, top_k=top_k)
        if not vector_hits:
            return []
        merged = self.hybrid_search_service.merge(self._hydrate_hits(vector_hits))
        reranked = self.rerank_service.rerank(query=query, items=merged)[:top_k]
        for item in reranked:
            item['citation'] = self.citation_service.build(item)
        return reranked

    def _hydrate_hits(self, vector_hits: list[dict]) -> list[dict]:
        results: list[dict] = []
        for hit in vector_hits:
            payload = hit['payload']
            results.append(
                {
                    'document_id': payload['document_id'],
                    'document_title': payload['title'],
                    'chunk_id': str(hit['id']),
                    'chunk_index': payload['chunk_index'],
                    'content': payload['content'],
                    'score': float(hit['score']),
                    'source_uri': payload.get('source_uri'),
                }
            )
        return results
