from __future__ import annotations

from app.services.aggregation_service import aggregation_service


class GatewayWellbeingService:
    async def get_insights(self, subject_id: str) -> dict:
        return await aggregation_service.get_wellbeing_insights(subject_id)


gateway_wellbeing_service = GatewayWellbeingService()
