from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db_session
from app.schemas.common import MessageOut
from app.schemas.verification import VerificationConfirmRequest, VerificationSendRequest
from app.services.verification_service import VerificationService

router = APIRouter()


@router.post("/send", response_model=MessageOut)
async def send_verification(
    payload: VerificationSendRequest,
    request: Request,
    user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
):
    return await VerificationService(db).send_verification_email(user.id, payload, request=request)


@router.post("/confirm", response_model=MessageOut)
async def confirm_verification(
    payload: VerificationConfirmRequest,
    request: Request,
    db: AsyncSession = Depends(get_db_session),
):
    return await VerificationService(db).confirm_email(payload, request=request)
