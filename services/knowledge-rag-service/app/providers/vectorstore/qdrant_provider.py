from qdrant_client import QdrantClient
from qdrant_client.http import models

from app.core.exceptions import ServiceUnavailableException
from app.providers.vectorstore.base import VectorStoreProvider


class QdrantVectorStoreProvider(VectorStoreProvider):
    def __init__(self, url: str, api_key: str | None = None):
        self.client = QdrantClient(url=url, api_key=api_key)

    def ensure_collection(self, collection_name: str, vector_size: int) -> None:
        try:
            collections = [item.name for item in self.client.get_collections().collections]
            if collection_name not in collections:
                self.client.create_collection(
                    collection_name=collection_name,
                    vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE),
                )
        except Exception as exc:
            raise ServiceUnavailableException('Vector store is unavailable', code='vectorstore_unavailable') from exc

    def upsert(self, collection_name: str, points: list[dict]) -> list[str]:
        try:
            qdrant_points = [
                models.PointStruct(id=point['id'], vector=point['vector'], payload=point['payload']) for point in points
            ]
            self.client.upsert(collection_name=collection_name, points=qdrant_points)
            return [str(point['id']) for point in points]
        except Exception as exc:
            raise ServiceUnavailableException('Vector store upsert failed', code='vectorstore_upsert_failed') from exc

    def search(self, collection_name: str, query_vector: list[float], top_k: int) -> list[dict]:
        try:
            hits = self.client.query_points(collection_name=collection_name, query=query_vector, limit=top_k).points
            return [
                {
                    'id': str(hit.id),
                    'score': float(hit.score),
                    'payload': dict(hit.payload or {}),
                }
                for hit in hits
            ]
        except Exception as exc:
            message = str(exc).lower()
            if 'not found' in message or 'does not exist' in message:
                return []
            raise ServiceUnavailableException('Vector store search failed', code='vectorstore_search_failed') from exc

    def delete(self, collection_name: str, ids: list[str]) -> None:
        if not ids:
            return
        try:
            self.client.delete(collection_name=collection_name, points_selector=models.PointIdsList(points=ids))
        except Exception as exc:
            message = str(exc).lower()
            if 'not found' in message or 'does not exist' in message:
                return
            raise ServiceUnavailableException('Vector store delete failed', code='vectorstore_delete_failed') from exc
