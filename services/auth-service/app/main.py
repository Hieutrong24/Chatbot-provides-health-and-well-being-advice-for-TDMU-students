from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers
from app.core.logger import configure_logging
from app.core.middleware import install_middleware
from app.db.session import close_engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    yield
    await close_engine()


settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    debug=settings.debug,
    lifespan=lifespan,
)
install_middleware(app)
register_exception_handlers(app)
app.include_router(api_router, prefix=settings.api_prefix)
