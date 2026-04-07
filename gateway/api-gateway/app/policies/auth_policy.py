from __future__ import annotations

from fastapi import Request

from app.core.exceptions import AuthenticationError, AuthorizationError
from app.schemas.common import UserPrincipal


def get_optional_user(request: Request) -> UserPrincipal | None:
    return getattr(request.state, "user", None)


def require_authenticated_user(request: Request) -> UserPrincipal:
    user = get_optional_user(request)
    if user is not None:
        return user
    auth_error = getattr(request.state, "auth_error", None)
    if auth_error:
        raise AuthenticationError(auth_error)
    raise AuthenticationError("Authentication required")


def require_role(request: Request, *roles: str) -> UserPrincipal:
    user = require_authenticated_user(request)
    if user.role not in roles:
        raise AuthorizationError("Insufficient permissions")
    return user
