from fastapi import APIRouter

from app.api.v1.endpoints import auth, chat, files, health, knowledge, mood, risk, sessions, wellbeing

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(mood.router, prefix="/mood", tags=["mood"])
api_router.include_router(wellbeing.router, prefix="/wellbeing", tags=["wellbeing"])
api_router.include_router(knowledge.router, prefix="/knowledge", tags=["knowledge"])
api_router.include_router(risk.router, prefix="/risk", tags=["risk"])
api_router.include_router(sessions.router, prefix="/sessions", tags=["sessions"])
api_router.include_router(files.router, prefix="/files", tags=["files"])
