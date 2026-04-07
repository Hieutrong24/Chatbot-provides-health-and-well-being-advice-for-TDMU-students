from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_admin, get_db_session
from app.schemas.admin import AdminUserListOut, SetAccountStatusRequest
from app.schemas.common import MessageOut
from app.services.auth_service import AuthService

router = APIRouter()


@router.get("/users", response_model=AdminUserListOut)
async def list_users(
    status: str | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    _: object = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db_session),
):
    return await AuthService(db).admin_list_users(status=status, limit=limit)


@router.post("/users/{user_id}/status", response_model=MessageOut)
async def set_status(
    user_id: str,
    payload: SetAccountStatusRequest,
    request: Request,
    admin=Depends(get_current_admin),
    db: AsyncSession = Depends(get_db_session),
):
    return await AuthService(db).admin_set_status(admin.id, user_id, payload, request=request)
