from __future__ import annotations

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from starlette import status

from app.utils.request_id import get_request_id
from app.utils.response_mapper import error_response


class GatewayException(Exception):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    code = "gateway_error"

    def __init__(self, message: str, *, status_code: int | None = None, code: str | None = None, details=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code or self.status_code
        self.code = code or self.code
        self.details = details


class AuthenticationError(GatewayException):
    status_code = status.HTTP_401_UNAUTHORIZED
    code = "authentication_error"


class AuthorizationError(GatewayException):
    status_code = status.HTTP_403_FORBIDDEN
    code = "authorization_error"


class PolicyViolationError(GatewayException):
    status_code = status.HTTP_403_FORBIDDEN
    code = "policy_violation"


class DownstreamServiceError(GatewayException):
    status_code = status.HTTP_502_BAD_GATEWAY
    code = "downstream_service_error"


class NotFoundError(GatewayException):
    status_code = status.HTTP_404_NOT_FOUND
    code = "not_found"


class ConflictError(GatewayException):
    status_code = status.HTTP_409_CONFLICT
    code = "conflict"


class RateLimitExceededError(GatewayException):
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    code = "rate_limit_exceeded"


class FileStorageError(GatewayException):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    code = "file_storage_error"


async def gateway_exception_handler(_: Request, exc: GatewayException):
    return error_response(
        message=exc.message,
        status_code=exc.status_code,
        request_id=get_request_id(),
        code=exc.code,
        details=exc.details,
    )


async def validation_exception_handler(_: Request, exc: RequestValidationError):
    return error_response(
        message="Validation failed",
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        request_id=get_request_id(),
        code="validation_error",
        details=exc.errors(),
    )


async def unhandled_exception_handler(_: Request, exc: Exception):
    return error_response(
        message="Internal server error",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        request_id=get_request_id(),
        code="internal_server_error",
        details=str(exc),
    )
