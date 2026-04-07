from fastapi import APIRouter, Depends

from app.api.deps import get_rerank_service
from app.schemas.rerank import RerankRequest, RerankResponse, RerankResponseItem

router = APIRouter()


@router.post('', response_model=RerankResponse)
def rerank(payload: RerankRequest, service=Depends(get_rerank_service)):
    items = service.rerank(query=payload.query, items=[item.model_dump() for item in payload.items])
    return RerankResponse(items=[RerankResponseItem(**item) for item in items])
