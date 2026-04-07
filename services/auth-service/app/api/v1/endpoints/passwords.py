from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db_session
from app.schemas.common import MessageOut
from app.schemas.password import ChangePasswordRequest, ForgotPasswordRequest, ResetPasswordRequest
from app.services.password_service import PasswordService

router = APIRouter()


@router.post("/forgot", response_model=MessageOut)
async def forgot_password(payload: ForgotPasswordRequest, request: Request, db: AsyncSession = Depends(get_db_session)):
    return await PasswordService(db).forgot_password(payload, request=request)


@router.post("/reset", response_model=MessageOut)
async def reset_password(payload: ResetPasswordRequest, request: Request, db: AsyncSession = Depends(get_db_session)):
    return await PasswordService(db).reset_password(payload, request=request)


@router.post("/change", response_model=MessageOut)
async def change_password(
    payload: ChangePasswordRequest,
    request: Request,
    user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
):
    return await PasswordService(db).change_password(user.id, payload, request=request)
