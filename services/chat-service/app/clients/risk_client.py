from __future__ import annotations

from typing import Any

import httpx

from app.core.config import get_settings


class RiskClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    def screen(self, text: str, session_id: str) -> dict[str, Any]:
        with httpx.Client(base_url=self.settings.risk_service_url.rstrip("/"), timeout=self.settings.request_timeout_seconds) as client:
            response = client.post(
                "/api/v1/screening",
                json={"session_id": session_id, "message": text},
            )
            response.raise_for_status()
            payload = response.json()

        score_payload = payload.get("score") or {}
        return {
            "risk_level": score_payload.get("severity", "low"),
            "score": float(score_payload.get("final_score", 0.0) or 0.0),
            "recommended_action": payload.get("recommended_action"),
            "incident_id": payload.get("incident_id"),
            "escalation_required": bool(payload.get("escalation_required")),
        }

    def trigger_escalation(
        self,
        *,
        incident_id: int,
        note: str,
        channel: str = "counselor",
    ) -> dict[str, Any]:
        with httpx.Client(base_url=self.settings.risk_service_url.rstrip("/"), timeout=self.settings.request_timeout_seconds) as client:
            response = client.post(
                "/api/v1/escalation",
                json={"incident_id": incident_id, "channel": channel, "note": note},
            )
            response.raise_for_status()
            return response.json()
