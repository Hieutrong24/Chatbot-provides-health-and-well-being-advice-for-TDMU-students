from fastapi import APIRouter

from app.api.v1.endpoints import escalation, health, incidents, screening

router = APIRouter()
router.include_router(health.router, tags=["health"])
router.include_router(screening.router, prefix="/screening", tags=["screening"])
router.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
router.include_router(escalation.router, prefix="/escalation", tags=["escalation"])
