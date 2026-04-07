from fastapi import APIRouter

from app.api.v1.endpoints import admin, auth, health, passwords, sessions, verification

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(sessions.router, prefix="/sessions", tags=["sessions"])
api_router.include_router(verification.router, prefix="/verification", tags=["verification"])
api_router.include_router(passwords.router, prefix="/passwords", tags=["passwords"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
