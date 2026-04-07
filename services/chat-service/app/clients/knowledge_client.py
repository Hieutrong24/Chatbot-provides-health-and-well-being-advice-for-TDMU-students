from __future__ import annotations

from typing import Any

import httpx

from app.core.config import get_settings

_DEFAULT_QUERY = "hỗ trợ sức khỏe tinh thần sinh viên"


class KnowledgeClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    def retrieve(self, query: str) -> dict[str, Any]:
        collection_slug = self._resolve_collection_slug()
        if not collection_slug:
            return {
                "summary": f"Không có collection khả dụng cho truy vấn: {(query or _DEFAULT_QUERY)[:160]}",
                "citations": [],
            }

        with httpx.Client(base_url=self.settings.knowledge_service_url.rstrip("/"), timeout=self.settings.request_timeout_seconds) as client:
            response = client.post(
                "/api/v1/retrieval",
                json={"query": (query or _DEFAULT_QUERY).strip() or _DEFAULT_QUERY, "collection_slug": collection_slug, "top_k": 5},
            )
            response.raise_for_status()
            payload = response.json()

        results = payload.get("results", []) if isinstance(payload, dict) else []
        citations = []
        summary_parts = []
        seen: set[str] = set()
        for item in results[:3]:
            content = (item.get("content") or "").strip()
            if content:
                summary_parts.append(content[:280])
            document_id = item.get("document_id")
            if document_id and document_id not in seen:
                seen.add(document_id)
                citations.append(
                    {
                        "id": document_id,
                        "title": item.get("document_title") or "Untitled",
                        "excerpt": content[:180],
                        "score": item.get("score", 0.0),
                        "source_uri": item.get("source_uri"),
                    }
                )

        return {
            "summary": "\n".join(summary_parts),
            "citations": citations,
        }

    def _resolve_collection_slug(self) -> str | None:
        if self.settings.knowledge_collection_slug:
            return self.settings.knowledge_collection_slug

        with httpx.Client(base_url=self.settings.knowledge_service_url.rstrip("/"), timeout=self.settings.request_timeout_seconds) as client:
            response = client.get("/api/v1/collections")
            response.raise_for_status()
            collections = response.json()

        if isinstance(collections, list) and collections:
            slug = collections[0].get("slug")
            if isinstance(slug, str) and slug.strip():
                return slug
        return None
