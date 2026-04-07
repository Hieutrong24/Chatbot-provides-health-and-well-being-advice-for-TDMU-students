from __future__ import annotations

from typing import Any
from uuid import uuid4

from app.clients.base_client import BaseClient
from app.core.config import get_settings

_DEFAULT_QUERY = "hỗ trợ sức khỏe tinh thần sinh viên"
_ARTICLE_CACHE: dict[str, dict[str, Any]] = {}


class KnowledgeServiceClient(BaseClient):
    service_name = "knowledge-rag-service"

    def __init__(self, base_url: str = ""):
        super().__init__(base_url)
        self.settings = get_settings()

    async def list_articles(self, query: str | None = None) -> list[dict[str, Any]]:
        effective_query = (query or _DEFAULT_QUERY).strip()

        async def mock() -> list[dict[str, Any]]:
            item = {
                "id": f"mock-{uuid4().hex[:8]}",
                "title": "Bài tập thư giãn cơ bản",
                "category": "retrieval",
                "tags": ["wellbeing", "support"],
                "excerpt": f"Kết quả mô phỏng cho truy vấn: {effective_query}",
                "content": f"Nội dung mô phỏng cho truy vấn: {effective_query}",
                "source_uri": None,
                "score": 0.5,
            }
            _ARTICLE_CACHE[item["id"]] = item
            return [item]

        collection_slug = await self._resolve_collection_slug()
        if not self.base_url or not collection_slug:
            return await mock()

        payload = await self.request_or_mock(
            method="POST",
            path="/api/v1/retrieval",
            json={"query": effective_query, "collection_slug": collection_slug, "top_k": 5},
            mock_handler=mock,
        )
        results = payload.get("results", []) if isinstance(payload, dict) else []
        articles: list[dict[str, Any]] = []
        seen: set[str] = set()
        for item in results:
            document_id = item.get("document_id")
            if not document_id or document_id in seen:
                continue
            seen.add(document_id)
            article = {
                "id": document_id,
                "title": item.get("document_title") or "Untitled",
                "category": "retrieval",
                "tags": [collection_slug],
                "excerpt": item.get("content") or "",
                "content": item.get("content") or "",
                "source_uri": item.get("source_uri"),
                "score": item.get("score", 0.0),
            }
            _ARTICLE_CACHE[document_id] = article
            articles.append(article)
        return articles

    async def get_article(self, article_id: str) -> dict[str, Any] | None:
        cached = _ARTICLE_CACHE.get(article_id)
        if cached is not None:
            return cached

        articles = await self.list_articles(query=article_id)
        for item in articles:
            if item.get("id") == article_id or item.get("title") == article_id:
                return item
        return None

    async def health(self) -> dict[str, Any]:
        async def mock() -> dict[str, Any]:
            return {"service": self.service_name, "status": "ok"}

        return await self.request_or_mock(method="GET", path="/api/v1/health", mock_handler=mock)

    async def _resolve_collection_slug(self) -> str | None:
        if self.settings.knowledge_collection_slug:
            return self.settings.knowledge_collection_slug

        async def mock() -> list[dict[str, Any]]:
            return []

        response = await self.request_or_mock(
            method="GET",
            path="/api/v1/collections",
            mock_handler=mock,
        )
        if isinstance(response, list) and response:
            slug = response[0].get("slug")
            if isinstance(slug, str) and slug.strip():
                return slug
        return None
