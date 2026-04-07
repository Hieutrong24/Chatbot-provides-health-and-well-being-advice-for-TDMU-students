from __future__ import annotations

from typing import List

from pydantic import BaseModel


class KnowledgeArticleSummary(BaseModel):
    id: str
    title: str
    category: str
    tags: List[str]
    excerpt: str


class KnowledgeArticleDetail(KnowledgeArticleSummary):
    content: str
