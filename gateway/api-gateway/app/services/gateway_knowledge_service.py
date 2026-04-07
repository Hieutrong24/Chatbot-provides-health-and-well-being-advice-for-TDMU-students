from __future__ import annotations

from app.clients.knowledge_service_client import KnowledgeServiceClient
from app.core.config import get_settings
from app.core.exceptions import NotFoundError


class GatewayKnowledgeService:
    def __init__(self):
        settings = get_settings()
        self.client = KnowledgeServiceClient(settings.knowledge_service_base_url)

    async def list_articles(self, query: str | None = None) -> list[dict]:
        return await self.client.list_articles(query=query)

    async def get_article(self, article_id: str) -> dict:
        article = await self.client.get_article(article_id)
        if article is None:
            raise NotFoundError("Article not found")
        return article


gateway_knowledge_service = GatewayKnowledgeService()
