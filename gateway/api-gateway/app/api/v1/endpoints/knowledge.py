from fastapi import APIRouter, Query, Request

from app.services.gateway_knowledge_service import gateway_knowledge_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.get("/articles", summary="List knowledge articles")
async def list_articles(request: Request, q: str | None = Query(default=None, alias="query")):
    items = await gateway_knowledge_service.list_articles(query=q)
    return success_response(data={"items": items, "total": len(items)}, request_id=request.state.request_id)


@router.get("/articles/{article_id}", summary="Get a knowledge article")
async def get_article(article_id: str, request: Request):
    article = await gateway_knowledge_service.get_article(article_id)
    return success_response(data=article, request_id=request.state.request_id)
