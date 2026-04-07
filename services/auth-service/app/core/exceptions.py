from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundError(AppError):
    def __init__(self, message: str = 'Resource not found'):
        super().__init__(message, 404)


class ConflictError(AppError):
    def __init__(self, message: str = 'Resource conflict'):
        super().__init__(message, 409)


class AuthenticationError(AppError):
    def __init__(self, message: str = 'Authentication failed'):
        super().__init__(message, 401)


class AuthorizationError(AppError):
    def __init__(self, message: str = 'Forbidden'):
        super().__init__(message, 403)


class PolicyViolationError(AppError):
    def __init__(self, message: str = 'Policy violation'):
        super().__init__(message, 422)


class ValidationError(AppError):
    def __init__(self, message: str = 'Validation failed'):
        super().__init__(message, 422)


class DownstreamServiceError(AppError):
    def __init__(self, message: str = 'Downstream service unavailable'):
        super().__init__(message, 503)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                'message': exc.message,
                'request_id': getattr(request.state, 'request_id', None),
            },
        )
