from fastapi import APIRouter

from app.api.v1.endpoints import anonymization, consent, health, mood_logs, preferences, profiles, wellbeing

api_router = APIRouter()
api_router.include_router(health.router, prefix='/health', tags=['health'])
api_router.include_router(consent.router, prefix='/consent', tags=['consent'])
api_router.include_router(profiles.router, prefix='/profiles', tags=['profiles'])
api_router.include_router(mood_logs.router, prefix='/mood-logs', tags=['mood_logs'])
api_router.include_router(mood_logs.router, prefix='/mood', tags=['mood'])
api_router.include_router(wellbeing.router, prefix='/wellbeing', tags=['wellbeing'])
api_router.include_router(preferences.router, prefix='/preferences', tags=['preferences'])
api_router.include_router(anonymization.router, prefix='/anonymization', tags=['anonymization'])
