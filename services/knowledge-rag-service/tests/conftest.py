import os
import sys
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.db.base import Base
from app.api.deps import get_db
from app.main import app
from app.models.collection import Collection
from app.models.source import Source
from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.models.indexing_job import IndexingJob


class FakeVectorStoreProvider:
    def __init__(self):
        self.collections: dict[str, dict[str, dict]] = {}

    def ensure_collection(self, collection_name: str, vector_size: int) -> None:
        self.collections.setdefault(collection_name, {})

    def upsert(self, collection_name: str, points: list[dict]) -> list[str]:
        bucket = self.collections.setdefault(collection_name, {})
        for point in points:
            bucket[point['id']] = point
        return [point['id'] for point in points]

    def search(self, collection_name: str, query_vector: list[float], top_k: int) -> list[dict]:
        bucket = self.collections.get(collection_name, {})
        scored = []
        for point in bucket.values():
            vector = point['vector']
            score = sum(a * b for a, b in zip(query_vector, vector))
            scored.append({'id': point['id'], 'score': score, 'payload': point['payload']})
        scored.sort(key=lambda item: item['score'], reverse=True)
        return scored[:top_k]

    def delete(self, collection_name: str, ids: list[str]) -> None:
        bucket = self.collections.get(collection_name, {})
        for item_id in ids:
            bucket.pop(item_id, None)


SQLALCHEMY_DATABASE_URL = 'sqlite+pysqlite:///:memory:'
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False}, poolclass=StaticPool)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
Base.metadata.create_all(bind=engine)


def override_get_db() -> Generator:
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
app.state.vectorstore_provider = FakeVectorStoreProvider()


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    app.state.vectorstore_provider = FakeVectorStoreProvider()
    with TestClient(app) as test_client:
        yield test_client
