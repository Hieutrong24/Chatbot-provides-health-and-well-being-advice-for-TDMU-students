from __future__ import annotations

from app.clients.risk_detection_service_client import RiskDetectionServiceClient
from app.core.config import get_settings


class GatewayRiskService:
    def __init__(self):
        settings = get_settings()
        self.client = RiskDetectionServiceClient(settings.risk_detection_service_base_url)

    async def analyze(self, text: str, session_id: str) -> dict:
        return await self.client.analyze_text(text=text, session_id=session_id)

    async def escalate(self, incident_id: int, note: str, channel: str = "counselor") -> dict:
        return await self.client.escalate(incident_id=incident_id, channel=channel, note=note)


gateway_risk_service = GatewayRiskService()
