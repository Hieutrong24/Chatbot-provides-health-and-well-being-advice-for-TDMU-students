from fastapi import APIRouter, Depends, Request, Response

from app.api.deps import get_principal
from app.schemas.common import UserPrincipal
from app.schemas.session import CreateSessionRequest
from app.services.gateway_chat_service import gateway_chat_service
from app.utils.response_mapper import success_response

router = APIRouter()


@router.post("", summary="Create a chat session")
async def create_session(
    payload: CreateSessionRequest,
    request: Request,
    response: Response,
    principal: UserPrincipal = Depends(get_principal),
):
    session = await gateway_chat_service.create_session(principal.id, title=payload.title)
    return success_response(data=session, status_code=201, request_id=request.state.request_id)


@router.get("", summary="List sessions")
async def list_sessions(
    request: Request,
    response: Response,
    principal: UserPrincipal = Depends(get_principal),
):
    sessions = await gateway_chat_service.list_sessions(principal.id)
    return success_response(data={"items": sessions, "total": len(sessions)}, request_id=request.state.request_id)


@router.get("/{session_id}", summary="Get a session")
async def get_session(
    session_id: str,
    request: Request,
    response: Response,
    principal: UserPrincipal = Depends(get_principal),
):
    session = await gateway_chat_service.get_session(principal.id, session_id)
    return success_response(data=session, request_id=request.state.request_id)


@router.delete("/{session_id}", summary="Delete a session")
async def delete_session(
    session_id: str,
    request: Request,
    response: Response,
    principal: UserPrincipal = Depends(get_principal),
):
    await gateway_chat_service.delete_session(principal.id, session_id)
    return success_response(data={"deleted": True}, message="Session deleted", request_id=request.state.request_id)
