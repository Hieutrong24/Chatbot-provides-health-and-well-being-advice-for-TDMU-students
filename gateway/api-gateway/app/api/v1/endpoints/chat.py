from fastapi import APIRouter, Depends, Request, Response

from app.api.deps import get_consented_principal
from app.schemas.chat import ChatMessageRequest
from app.schemas.common import UserPrincipal
from app.services.gateway_chat_service import gateway_chat_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.post("/messages", summary="Send a chat message")
async def send_message(
    payload: ChatMessageRequest,
    request: Request,
    _: Response,
    principal: UserPrincipal = Depends(get_consented_principal),
):
    data = await gateway_chat_service.send_message(
        subject_id=principal.id,
        payload=payload,
        request_id=request.state.request_id,
    )
    return success_response(data=data, message="Message processed", request_id=request.state.request_id)
