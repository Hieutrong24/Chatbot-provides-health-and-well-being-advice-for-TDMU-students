from collections.abc import AsyncGenerator

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.jwt_adapter import decode_access_token
from app.core.exceptions import AuthenticationError
from app.db.session import get_db
from app.repositories.user_repository import UserRepository

bearer_scheme = HTTPBearer(auto_error=False)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async for session in get_db():
        yield session


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db_session),
):
    if credentials is None:
        raise AuthenticationError("Missing bearer token")
    payload = decode_access_token(credentials.credentials)
    user = await UserRepository(db).get_by_id(payload["sub"])
    if user is None:
        raise AuthenticationError("Authenticated user not found")
    return user


async def get_current_admin(user=Depends(get_current_user)):
    if user.role != "admin":
        raise AuthenticationError("Admin role required")
    return user
