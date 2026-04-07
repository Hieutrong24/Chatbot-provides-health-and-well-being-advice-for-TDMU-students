from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import AppException


def register_middleware(app: FastAPI) -> None:
    @app.middleware('http')
    async def add_process_time_header(request: Request, call_next):
        response = await call_next(request)
        response.headers['X-Service-Name'] = 'user-mood-service'
        return response

    @app.exception_handler(AppException)
    async def handle_app_exception(_: Request, exc: AppException):
        return JSONResponse(status_code=exc.status_code, content={'detail': exc.detail})
