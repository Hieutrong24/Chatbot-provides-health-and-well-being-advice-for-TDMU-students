from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db_session
from app.schemas.common import MessageOut
from app.schemas.session import SessionListOut
from app.services.session_service import SessionService

router = APIRouter()


@router.get("", response_model=SessionListOut)
async def list_sessions(user=Depends(get_current_user), db: AsyncSession = Depends(get_db_session)):
    return await SessionService(db).list_sessions(user.id)


@router.delete("/{session_id}", response_model=MessageOut)
async def revoke_session(
    session_id: str,
    request: Request,
    user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
):
    return await SessionService(db).revoke_session(user.id, session_id, request=request)


@router.delete("/revoke-all", response_model=MessageOut)
async def revoke_all_sessions(
    request: Request,
    user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
):
    return await SessionService(db).revoke_all_sessions(user.id, request=request)
