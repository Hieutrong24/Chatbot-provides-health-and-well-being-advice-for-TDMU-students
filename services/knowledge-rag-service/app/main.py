from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.exceptions import AppException
from app.core.logger import get_logger
from app.core.middleware import RequestContextMiddleware

settings = get_settings()
logger = get_logger(__name__)
app = FastAPI(title=settings.app_name, debug=settings.app_debug)
app.add_middleware(RequestContextMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)
app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    logger.warning('application_error', extra={'path': request.url.path, 'method': request.method, 'detail': exc.message, 'code': exc.code})
    return JSONResponse(
        status_code=exc.status_code,
        content={'detail': exc.message, 'code': exc.code or 'application_error'},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception('unhandled_error', extra={'path': request.url.path, 'method': request.method})
    return JSONResponse(status_code=500, content={'detail': 'Internal server error', 'code': 'internal_server_error'})
