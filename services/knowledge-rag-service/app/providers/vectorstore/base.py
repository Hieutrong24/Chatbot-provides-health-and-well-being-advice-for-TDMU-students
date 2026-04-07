from abc import ABC, abstractmethod


class VectorStoreProvider(ABC):
    @abstractmethod
    def ensure_collection(self, collection_name: str, vector_size: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def upsert(self, collection_name: str, points: list[dict]) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def search(self, collection_name: str, query_vector: list[float], top_k: int) -> list[dict]:
        raise NotImplementedError

    @abstractmethod
    def delete(self, collection_name: str, ids: list[str]) -> None:
        raise NotImplementedError
