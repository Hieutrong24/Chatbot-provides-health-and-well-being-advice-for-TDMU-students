from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.middleware import register_middleware

app = FastAPI(title=settings.app_name, version="1.0.0")
register_middleware(app)
app.include_router(api_router, prefix="/api/v1")