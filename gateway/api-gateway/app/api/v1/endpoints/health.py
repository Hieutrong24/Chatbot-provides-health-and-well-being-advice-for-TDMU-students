from fastapi import APIRouter, Request

from app.services.routing_service import routing_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.get("/health", summary="Gateway health check")
async def health_check(request: Request):
    payload = await routing_service.health_status()
    return success_response(data=payload, request_id=request.state.request_id)
