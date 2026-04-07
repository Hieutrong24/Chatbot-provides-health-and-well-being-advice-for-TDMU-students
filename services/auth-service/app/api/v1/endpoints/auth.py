from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db_session
from app.schemas.auth import LoginRequest, LogoutRequest, RegisterRequest
from app.schemas.token import RefreshTokenRequest, TokenPairOut
from app.schemas.common import MessageOut
from app.schemas.auth import AuthenticatedUserOut, UserOut
from app.services.auth_service import AuthService

router = APIRouter()


@router.post("/register", response_model=UserOut, status_code=201)
async def register(payload: RegisterRequest, request: Request, db: AsyncSession = Depends(get_db_session)):
    service = AuthService(db)
    return await service.register(payload, request=request)


@router.post("/login", response_model=TokenPairOut)
async def login(payload: LoginRequest, request: Request, db: AsyncSession = Depends(get_db_session)):
    service = AuthService(db)
    return await service.login(payload, request=request)


@router.post("/refresh", response_model=TokenPairOut)
async def refresh(payload: RefreshTokenRequest, request: Request, db: AsyncSession = Depends(get_db_session)):
    service = AuthService(db)
    return await service.refresh(payload, request=request)


@router.post("/logout", response_model=MessageOut)
async def logout(
    payload: LogoutRequest,
    request: Request,
    user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
):
    service = AuthService(db)
    return await service.logout(user_id=user.id, payload=payload, request=request)


@router.get("/me", response_model=AuthenticatedUserOut)
async def me(user=Depends(get_current_user), db: AsyncSession = Depends(get_db_session)):
    service = AuthService(db)
    return await service.me(user.id)
