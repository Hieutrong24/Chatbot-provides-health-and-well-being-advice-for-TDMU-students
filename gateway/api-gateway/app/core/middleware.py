from __future__ import annotations

import time

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from app.core.config import get_settings
from app.core.constants import ANON_SESSION_HEADER, RATE_LIMIT_EXEMPT_PATHS, REQUEST_ID_HEADER
from app.core.exceptions import AuthenticationError
from app.core.logger import get_logger
from app.core.rate_limit import HybridRateLimiter
from app.core.security import decode_access_token
from app.schemas.common import UserPrincipal
from app.services.audit_service import audit_service
from app.utils.header_utils import extract_bearer_token
from app.utils.ip_utils import get_client_ip
from app.utils.request_id import clear_request_id, generate_request_id, set_request_id

logger = get_logger(__name__)
rate_limiter = HybridRateLimiter()


class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get(REQUEST_ID_HEADER) or generate_request_id()
        request.state.request_id = request_id
        set_request_id(request_id)

        token = extract_bearer_token(request)
        if token:
            request.state.access_token = token
            try:
                payload = decode_access_token(token)
                request.state.user = UserPrincipal(
                    id=str(payload["sub"]),
                    email=payload.get("email"),
                    role=payload.get("role", "user"),
                    is_anonymous=False,
                )
            except AuthenticationError as exc:
                request.state.auth_error = str(exc)

        start = time.perf_counter()
        response: Response | None = None
        try:
            response = await call_next(request)
            if getattr(request.state, "anon_session_id", None):
                response.headers[ANON_SESSION_HEADER] = request.state.anon_session_id
                response.set_cookie(
                    key="anon_session_id",
                    value=request.state.anon_session_id,
                    httponly=True,
                    samesite="lax",
                    secure=False,
                )
            return response
        finally:
            duration_ms = round((time.perf_counter() - start) * 1000, 2)
            if response is not None:
                response.headers[REQUEST_ID_HEADER] = request_id
            audit_service.log_event(
                "request.completed",
                {
                    "path": request.url.path,
                    "method": request.method,
                    "status_code": getattr(response, "status_code", 500),
                    "client_ip": get_client_ip(request),
                    "duration_ms": duration_ms,
                    "request_id": request_id,
                    "user_id": getattr(getattr(request.state, "user", None), "id", None),
                },
            )
            clear_request_id()


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        settings = get_settings()
        path = request.url.path
        if path in RATE_LIMIT_EXEMPT_PATHS:
            return await call_next(request)

        ip = get_client_ip(request)
        allowed, count, retry_after = await rate_limiter.hit(
            key=f"ratelimit:{ip}",
            limit=settings.rate_limit_per_minute,
            window_seconds=settings.rate_limit_window_seconds,
        )
        if not allowed:
            from app.utils.response_mapper import error_response

            response = error_response(
                message="Rate limit exceeded",
                status_code=429,
                request_id=getattr(request.state, "request_id", None),
                code="rate_limit_exceeded",
                details={"retry_after_seconds": retry_after, "current_count": count},
            )
            response.headers["Retry-After"] = str(retry_after)
            return response

        response = await call_next(request)
        response.headers["X-RateLimit-Limit"] = str(settings.rate_limit_per_minute)
        response.headers["X-RateLimit-Remaining"] = str(max(settings.rate_limit_per_minute - count, 0))
        response.headers["X-RateLimit-Reset"] = str(retry_after)
        return response
