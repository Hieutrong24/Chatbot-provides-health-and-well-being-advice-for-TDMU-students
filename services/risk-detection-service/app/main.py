from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import router as api_router
from app.core.config import settings
from app.core.middleware import register_exception_handlers, register_middleware


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Khong dung Base.metadata.create_all() o day.
    # Tao bang qua migration/alembic.
    yield


app = FastAPI(
    title=settings.app_name,
    lifespan=lifespan,
)

register_middleware(app)
register_exception_handlers(app)
app.include_router(api_router, prefix=settings.api_v1_prefix)