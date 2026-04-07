from fastapi import APIRouter, Depends, Request, Response

from app.api.deps import get_consented_principal
from app.schemas.common import UserPrincipal
from app.services.gateway_mood_service import gateway_mood_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.post("/entries", summary="Submit a mood entry")
async def submit_mood(
    request: Request,
    _: Response,
    principal: UserPrincipal = Depends(get_consented_principal),
):
    payload = await request.json()
    data = await gateway_mood_service.submit_entry(principal.id, payload)
    return success_response(data=data, message="Mood entry saved", status_code=201, request_id=request.state.request_id)


@router.get("/entries", summary="List mood entries for current subject")
async def list_mood_entries(
    request: Request,
    _: Response,
    principal: UserPrincipal = Depends(get_consented_principal),
):
    data = await gateway_mood_service.list_entries(principal.id)
    return success_response(data={"items": data, "total": len(data)}, request_id=request.state.request_id)
