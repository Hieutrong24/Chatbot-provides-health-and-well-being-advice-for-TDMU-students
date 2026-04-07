from __future__ import annotations

import asyncio
from datetime import datetime, timezone

from app.services.gateway_chat_service import gateway_chat_service
from app.services.gateway_knowledge_service import gateway_knowledge_service
from app.services.gateway_mood_service import gateway_mood_service
from app.services.gateway_risk_service import gateway_risk_service


class RoutingService:
    async def health_status(self) -> dict:
        services = [
            ("chat-service", gateway_chat_service.client.health),
            ("knowledge-rag-service", gateway_knowledge_service.client.health),
            ("user-mood-service", gateway_mood_service.client.health),
            ("risk-detection-service", gateway_risk_service.client.health),
        ]
        results = await asyncio.gather(*(handler() for _, handler in services), return_exceptions=True)

        downstream = []
        for (service_name, _), result in zip(services, results, strict=False):
            if isinstance(result, Exception):
                downstream.append({"service": service_name, "status": "degraded", "detail": str(result)})
            else:
                downstream.append({
                    "service": result.get("service", service_name),
                    "status": result.get("status", "unknown"),
                })

        overall = "ok" if all(item.get("status") == "ok" for item in downstream) else "degraded"
        return {
            "gateway": {
                "service": "api-gateway",
                "status": overall,
                "checked_at": datetime.now(timezone.utc).isoformat(),
            },
            "downstream": downstream,
        }


routing_service = RoutingService()
